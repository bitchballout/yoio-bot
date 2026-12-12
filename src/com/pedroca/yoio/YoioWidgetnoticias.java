package com.pedroca.yoio;
import android.app.PendingIntent;import android.appwidget.*;import android.content.*;import android.widget.RemoteViews;
public class YoioWidgetnoticias extends AppWidgetProvider{
 public void onUpdate(Context c,AppWidgetManager m,int[] ids){
  for(int id:ids){
   RemoteViews v=new RemoteViews(c.getPackageName(),c.getResources().getIdentifier("widget_noticias","layout",c.getPackageName()));
   PendingIntent p=PendingIntent.getActivity(c,0,new Intent(c,MainActivity.class),PendingIntent.FLAG_IMMUTABLE);
   v.setOnClickPendingIntent(c.getResources().getIdentifier("widget_root","id",c.getPackageName()),p);
   m.updateAppWidget(id,v);
  }
 }
}
