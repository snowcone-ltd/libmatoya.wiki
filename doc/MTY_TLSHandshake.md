Perform the next step in the TLS handshake.  

This function should be called in a loop, feeding in TLS messages received from the host and sending output data to the host via `writeFunc`.  

```C  
MTY_Async MTY_TLSHandshake(
    MTY_TLS *        ctx,
    const void *     buf,
    size_t           size,
    MTY_TLSWriteFunc writeFunc,
    void *           opaque
);
```  
## Parameters  
**`ctx` (`MTY_TLS *`)**  

An `MTY_TLS` context.  
###  
**`buf` (`const void *`)**  

Input buffer with a TLS message received from the host. May be `NULL` on the first call to this function to generate the Client Hello.  
###  
**`size` (`size_t`)**  

Size in bytes of `buf`.  
###  
**`writeFunc` ([`MTY_TLSWriteFunc`](MTY_TLSWriteFunc))**  

Function called when output data is ready to be sent to the host.  
###  
**`opaque` (`void *`)**  

Passed to `writeFunc` when it is called.  
###  
## Return value  
**[`MTY_Async`](MTY_Async)**  

[`MTY_ASYNC_OK`](MTY_Async) means the handshake has completed successfully.

 [`MTY_ASYNC_CONTINUE`](MTY_Async) means the handshake needs more data to complete.

 [`MTY_ASYNC_ERROR`](MTY_Async) means an error has occurred. Call [`MTY_GetLog`](MTY_GetLog) for details.  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp;  
## See also  
[Module: TLS](TLS)  

