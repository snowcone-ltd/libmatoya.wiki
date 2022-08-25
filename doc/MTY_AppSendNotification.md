Send a system-wide notification (toast).  

A tray icon must be set via [`MTY_AppSetTray`](MTY_AppSetTray) for notifications to work.  

```C  
void MTY_AppSendNotification(
    MTY_App *    ctx,
    const char * title,
    const char * msg
);
```  
## Parameters  
**`ctx` (`MTY_App *`)**  

The `MTY_App`.  
###  
**`title` (`const char *`)**  

Title of the notification.  
###  
**`msg` (`const char *`)**  

Body of the notification.  
###  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp;  
## See also  
[Module: App](App)  

