package in.mintpocket.personal;
import android.webkit.*;
import android.app.Activity;
public class Main extends Activity {
 WebView w;
 @JavascriptInterface public String read(){return getPreferences(0).getString("ledger","[]");}
 @JavascriptInterface public boolean save(String data){return getPreferences(0).edit().putString("ledger",data).commit();}
 public void onCreate(android.os.Bundle b){
 super.onCreate(b);
 getWindow().setStatusBarColor(0xff073e39);
 w=new WebView(this);setContentView(w);
 w.getSettings().setJavaScriptEnabled(true);
 w.getSettings().setAllowFileAccess(false);
 w.getSettings().setAllowContentAccess(false);
 w.setWebChromeClient(new WebChromeClient());
 w.setWebViewClient(new WebViewClient(){public boolean shouldOverrideUrlLoading(WebView v, WebResourceRequest r){return true;}});
 w.addJavascriptInterface(this,"Pocket");
 w.loadUrl("file:///android_asset/index.html");
 }
 public void onBackPressed(){w.evaluateJavascript("closeSheet()",new ValueCallback<String>(){public void onReceiveValue(String s){if(!"true".equals(s))moveTaskToBack(true);}});}
}
