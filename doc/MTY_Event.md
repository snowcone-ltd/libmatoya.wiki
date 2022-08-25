App event encapsulating all event types.  

First inspect the `type` member to determine what kind of event it is, then choose one of the members from the nameless `union`.  

```C  
typedef struct {
    MTY_EventType       type;
    MTY_Window          window;
                        
    union {             
        MTY_ControllerEvent controller;
        MTY_ScrollEvent     scroll;
        MTY_ButtonEvent     button;
        MTY_MotionEvent     motion;
        MTY_DropEvent       drop;
        MTY_PenEvent        pen;
        MTY_KeyEvent        key;
        MTY_HIDEvent        hid;
                            
        const char *        reopenArg;
        const char *        webviewText;
        uint32_t            hotkey;
        uint32_t            trayID;
        char                text[8];
        bool                focus;
    };                  
} MTY_Event;
```  
## Members  
**`type` ([`MTY_EventType`](MTY_EventType))**  

The type of event determining which member in the `union` is valid.  
###  
**`window` ([`MTY_Window`](App#basic-typedefs))**  

The window associated with the event.  
###  
**`controller` ([`MTY_ControllerEvent`](MTY_ControllerEvent))**  

Valid on [`MTY_EVENT_CONTROLLER`](MTY_EventType), [`MTY_EVENT_CONNECT`](MTY_EventType), and [`MTY_EVENT_DISCONNECT`](MTY_EventType).  
###  
**`scroll` ([`MTY_ScrollEvent`](MTY_ScrollEvent))**  

Valid on [`MTY_EVENT_SCROLL`](MTY_EventType).  
###  
**`button` ([`MTY_ButtonEvent`](MTY_ButtonEvent))**  

Valid on [`MTY_EVENT_BUTTON`](MTY_EventType).  
###  
**`motion` ([`MTY_MotionEvent`](MTY_MotionEvent))**  

Valid on [`MTY_EVENT_MOTION`](MTY_EventType).  
###  
**`drop` ([`MTY_DropEvent`](MTY_DropEvent))**  

Valid on [`MTY_EVENT_DROP`](MTY_EventType).  
###  
**`pen` ([`MTY_PenEvent`](MTY_PenEvent))**  

Valid on [`MTY_EVENT_PEN`](MTY_EventType).  
###  
**`key` ([`MTY_KeyEvent`](MTY_KeyEvent))**  

Valid on [`MTY_EVENT_KEY`](MTY_EventType).  
###  
**`hid` ([`MTY_HIDEvent`](MTY_HIDEvent))**  

Valid on [`MTY_EVENT_HID`](MTY_EventType).  
###  
**`reopenArg` (`const char *`)**  

Valid on [`MTY_EVENT_REOPEN`](MTY_EventType), the argument supplied.  
###  
**`webviewText` (`const char *`)**  

Valid on [`MTY_EVENT_WEBVIEW_TEXT`](MTY_EventType), text sent from the WebView's JavaScript enitronment.  
###  
**`hotkey` (`uint32_t`)**  

Valid on [`MTY_EVENT_HOTKEY`](MTY_EventType), the `id` set via [`MTY_AppSetHotkey`](MTY_AppSetHotkey).  
###  
**`trayID` (`uint32_t`)**  

Valid on [`MTY_EVENT_TRAY`](MTY_EventType), the menu `id` set via [`MTY_AppSetTray`](MTY_AppSetTray).  
###  
**`text[8]` (`char`)**  

Valid on [`MTY_EVENT_TEXT`](MTY_EventType), the UTF-8 text.  
###  
**`focus` (`bool`)**  

Valid on [`MTY_EVENT_FOCUS`](MTY_EventType), the focus state.  
###  
## See also  
[Module: App](App)  

