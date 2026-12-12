package com.pedroca.yoio;
import android.app.PendingIntent;
import android.appwidget.AppWidgetManager;
import android.appwidget.AppWidgetProvider;
import android.content.Context;
import android.content.Intent;
import android.widget.RemoteViews;
public class YoioWidget extends AppWidgetProvider{
 public void onUpdate(Context c,AppWidgetManager m,int[] ids){
  for(int id:ids){
   RemoteViews v=new RemoteViews(c.getPackageName(),c.getResources().getIdentifier("widget_yoio","layout",c.getPackageName()));
   Intent i=new Intent(c,MainActivity.class);
   PendingIntent p=PendingIntent.getActivity(c,0,i,PendingIntent.FLAG_IMMUTABLE);
   v.setOnClickPendingIntent(c.getResources().getIdentifier("widget_root","id",c.getPackageName()),p);
   m.updateAppWidget(id,v);
  }
 }
}
