package com.pedroca.yoio;
import android.content.*;
import android.database.Cursor;
import android.database.sqlite.*;
import com.pedroca.yoio.motor.BuscaLocal;
import java.util.*;
/** 12.3 SQLite do Android com FTS5 (fallback FTS4, depois LIKE):
 * indice local das mensagens das conversas salvas pro
 * !busca-local achar onde ja falaram de um tema, sem internet.
 * As conversas continuam salvas como antes (prefs + conta);
 * este banco e so indice de busca, reconstruido a cada save —
 * apagar ele nao perde conversa nenhuma. FTS5 depende do
 * SQLite do aparelho: tenta FTS5, se o aparelho nao tiver cai
 * pra FTS4, e se nem isso, busca com LIKE na tabela docs. */
public final class BancoLocal extends SQLiteOpenHelper{
 private String modo="LIKE";
 public BancoLocal(Context ctx){
  super(ctx,"yoio.db",null,1);}
 public String modo(){ return modo; }
 @Override public void onCreate(SQLiteDatabase db){
  db.execSQL(BuscaLocal.SQL_DOCS);
  criarFts(db);}
 @Override public void onUpgrade(SQLiteDatabase db,int de,int para){
  db.execSQL("DROP TABLE IF EXISTS docs_fts");
  db.execSQL("DROP TABLE IF EXISTS docs");
  onCreate(db);}
 private void criarFts(SQLiteDatabase db){
  try{ db.execSQL(BuscaLocal.SQL_FTS5); modo="FTS5"; return; }
  catch(Throwable ignored){}
  try{ db.execSQL(BuscaLocal.SQL_FTS4); modo="FTS4"; return; }
  catch(Throwable ignored){}
  modo="LIKE";}
 private boolean temFts(SQLiteDatabase db){
  Cursor c=db.rawQuery("SELECT name FROM sqlite_master "
   +"WHERE type='table' AND name='docs_fts'",null);
  boolean tem=c.moveToFirst(); c.close();
  if(tem&&"LIKE".equals(modo))modo="FTS5/FTS4";
  return tem;}
 /** Reconstroi o indice com as mensagens atuais (chat, autor, texto). */
 public synchronized void reindexar(List<String[]> mensagens){
  try{
   SQLiteDatabase db=getWritableDatabase();
   db.beginTransaction();
   try{
    db.delete("docs",null,null);
    boolean fts=temFts(db);
    if(fts)db.delete("docs_fts",null,null);
    long agora=System.currentTimeMillis();
    for(String[] m:mensagens){
     if(m==null||m.length<3||m[2]==null||m[2].trim().length()==0)
      continue;
     ContentValues v=new ContentValues();
     v.put("chat_id",m[0]); v.put("autor",m[1]);
     v.put("texto",m[2]); v.put("ts",agora);
     db.insert("docs",null,v);
     if(fts){
      ContentValues f=new ContentValues();
      f.put("texto",m[2]); f.put("chat_id",m[0]); f.put("autor",m[1]);
      db.insert("docs_fts",null,f);}}
    db.setTransactionSuccessful();
   }finally{ db.endTransaction(); }
  }catch(Throwable ignored){}}
 /** Busca local: FTS5/FTS4 com MATCH, fallback LIKE. */
 public synchronized List<String[]> buscar(String termo,int max){
  List<String[]> out=new ArrayList<String[]>();
  String consulta=BuscaLocal.montarConsultaFts(termo);
  if(consulta.length()==0)return out;
  try{
   SQLiteDatabase db=getReadableDatabase();
   if(temFts(db)){
    Cursor c=db.rawQuery("SELECT autor,texto FROM docs_fts "
     +"WHERE docs_fts MATCH ? LIMIT ?",
     new String[]{consulta,String.valueOf(max)});
    while(c.moveToNext())out.add(new String[]{c.getString(0),c.getString(1)});
    c.close();
    if(!out.isEmpty())return out;}
   Cursor c=db.rawQuery("SELECT autor,texto FROM docs "
    +"WHERE texto LIKE ? ESCAPE '\\' LIMIT ?",
    new String[]{BuscaLocal.montarLike(termo),String.valueOf(max)});
   while(c.moveToNext())out.add(new String[]{c.getString(0),c.getString(1)});
   c.close();
  }catch(Throwable ignored){}
  return out;}
 public synchronized int total(){
  try{
   Cursor c=getReadableDatabase()
    .rawQuery("SELECT COUNT(*) FROM docs",null);
   int n=c.moveToFirst()?c.getInt(0):0; c.close(); return n;
  }catch(Throwable e){ return 0; }}}
