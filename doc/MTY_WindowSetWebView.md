Set a WebView overlaying a native window.  

This will essentially overlay an entire web browser over the native window. To communicate with the WebView, see [`MTY_WebViewSendText`](MTY_WebViewSendText) and [`MTY_EVENT_WEBVIEW_TEXT`](MTY_EventType). The WebView is based off of Windows' WebView2 system shipped with Windows 11 and Apple's WKWebView framework.  

```C  
bool MTY_WindowSetWebView(
    MTY_App *    app,
    MTY_Window   window,
    const char * dir,
    bool         debug
);
```  
## Parameters  
**`app` (`MTY_App *`)**  

The `MTY_App`.  
###  
**`window` ([`MTY_Window`](App#basic-typedefs))**  

An [`MTY_Window`](App#basic-typedefs).  
###  
**`dir` (`const char *`)**  

Path to where temporary files related to the WebView will be stored (Windows only). If [`MTY_WebViewIsSteam`](MTY_WebViewIsSteam) returns `true`, `dir` will be interpreted as the directory where the Steam API shared object resides (i.e. `libsteam_api.so`).  
###  
**`debug` (`bool`)**  

Set to `true` to enable debugging tools.  
###  
## Return value  
**`bool`**  

Returns `true` on success, `false` if the WebView failed to be set or already exists.  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp;  
## See also  
[Module: App](App)  

