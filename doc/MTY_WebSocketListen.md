Listen for incoming WebSocket connections.  

WebSocket servers currently do not support secure connections.  

```C  
MTY_WebSocket *MTY_WebSocketListen(
    const char * ip,
    uint16_t     port
);
```  
## Parameters  
**`ip` (`const char *`)**  

Local IP address to bind to.  
###  
**`port` (`uint16_t`)**  

Local port to bind to.  
###  
## Return value  
**`MTY_WebSocket *`**  

On failure, `NULL` is returned. Call [`MTY_GetLog`](MTY_GetLog) for details.

 The returned `MTY_WebSocket` must be destroyed with [`MTY_WebSocketDestroy`](MTY_WebSocketDestroy).  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp; <img alt="Web" src="https://user-images.githubusercontent.com/328897/112064359-34ca4500-8b39-11eb-93f8-575813e10b01.png" />&nbsp;&nbsp;  
## See also  
[Module: Net](Net)  

