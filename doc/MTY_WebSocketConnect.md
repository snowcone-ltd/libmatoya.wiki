Connect to a WebSocket endpoint.  

```C  
MTY_WebSocket *MTY_WebSocketConnect(
    const char * host,
    uint16_t     port,
    bool         secure,
    const char * path,
    const char * headers,
    uint32_t     timeout,
    uint16_t *   upgradeStatus
);
```  
## Parameters  
**`host` (`const char *`)**  

Hostname.  
###  
**`port` (`uint16_t`)**  

Port. May be set to 0 to use either port 80 or 443 depending on the value of the `secure` argument.  
###  
**`secure` (`bool`)**  

If `true`, make a WSS connection, otherwise WS.  
###  
**`path` (`const char *`)**  

Path to the resource.  
###  
**`headers` (`const char *`)**  

HTTP header key/value pairs in the format `Key:Value` separated by newline characters.

 May be `NULL` for no additional headers.  
###  
**`timeout` (`uint32_t`)**  

Time to wait in milliseconds for connection.  
###  
**`upgradeStatus` (`uint16_t *`)**  

Set to the HTTP response status code of the WebSocket upgrade request. This value is set even on failure.  
###  
## Return value  
**`MTY_WebSocket *`**  

On failure, `NULL` is returned. Call [`MTY_GetLog`](MTY_GetLog) for details.

 The returned `MTY_WebSocket` must be destroyed with [`MTY_WebSocketDestroy`](MTY_WebSocketDestroy).  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp; <img alt="Web" src="https://user-images.githubusercontent.com/328897/112064359-34ca4500-8b39-11eb-93f8-575813e10b01.png" />&nbsp;&nbsp;  
## See also  
[Module: Net](Net)  

