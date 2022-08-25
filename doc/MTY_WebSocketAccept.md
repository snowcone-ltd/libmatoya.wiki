Accept a new WebSocket connection.  

WebSocket servers currently do not support secure connections.  

```C  
MTY_WebSocket *MTY_WebSocketAccept(
    MTY_WebSocket *      ctx,
    const char * const * origins,
    uint32_t             numOrigins,
    bool                 secureOrigin,
    uint32_t             timeout
);
```  
## Parameters  
**`ctx` (`MTY_WebSocket *`)**  

An `MTY_WebSocket`.  
###  
**`origins` (`const char * const *`)**  

An array of strings determining the allowed client origins to accept connections from. May be `NULL` to ignore this behavior.  
###  
**`numOrigins` (`uint32_t`)**  

The number of elements in `origins`, or 0 if `origins` is `NULL`.  
###  
**`secureOrigin` (`bool`)**  

Only accept origins that begin with `https://`.  
###  
**`timeout` (`uint32_t`)**  

Time to wait in milliseconds for a new connection before returning `NULL`.  
###  
## Return value  
**`MTY_WebSocket *`**  

On timeout, `NULL` is returned.

 The returned `MTY_WebSocket` must be destroyed with [`MTY_WebSocketDestroy`](MTY_WebSocketDestroy).  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp; <img alt="Web" src="https://user-images.githubusercontent.com/328897/112064359-34ca4500-8b39-11eb-93f8-575813e10b01.png" />&nbsp;&nbsp;  
## See also  
[Module: Net](Net)  

