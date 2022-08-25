Read a message from a WebSocket.  

```C  
MTY_Async MTY_WebSocketRead(
    MTY_WebSocket * ctx,
    uint32_t        timeout,
    char *          msg,
    size_t          size
);
```  
## Parameters  
**`ctx` (`MTY_WebSocket *`)**  

An `MTY_WebSocket`.  
###  
**`timeout` (`uint32_t`)**  

Time to wait in milliseconds for a message to become available.  
###  
**`msg` (`char *`)**  

Output message buffer.  
###  
**`size` (`size_t`)**  

Size in bytes of `msg`.  
###  
## Return value  
**[`MTY_Async`](MTY_Async)**  

[`MTY_ASYNC_OK`](MTY_Async) means a message has been successfully read into `msg`.

 [`MTY_ASYNC_CONTINUE`](MTY_Async) means the `timeout` has been reached without a message.

 [`MTY_ASYNC_ERROR`](MTY_Async) means an error has occurred. Call [`MTY_GetLog`](MTY_GetLog) for details.  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp; <img alt="Web" src="https://user-images.githubusercontent.com/328897/112064359-34ca4500-8b39-11eb-93f8-575813e10b01.png" />&nbsp;&nbsp;  
## See also  
[Module: Net](Net)  

