Function called when DTLS handshake data is ready to be sent.  

```C  
typedef bool (*MTY_DTLSWriteFunc)(
    const void * buf,
    size_t       size,
    void *       opaque
);
```  
## Parameters  
**`buf` (`const void *`)**  

The outbound DTLS message.  
###  
**`size` (`size_t`)**  

Size in bytes of `buf`.  
###  
**`opaque` (`void *`)**  

Pointer set via [`MTY_DTLSHandshake`](MTY_DTLSHandshake).  
###  
## Return value  
**`bool`**  

Return `true` on success, `false` on failure. Returning `false` will cause [`MTY_DTLSHandshake`](MTY_DTLSHandshake) to return [`MTY_ASYNC_ERROR`](MTY_Async).  
## See also  
[Module: DTLS](DTLS)  

