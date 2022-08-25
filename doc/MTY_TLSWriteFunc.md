Function called when TLS handshake data is ready to be sent.  

```C  
typedef bool (*MTY_TLSWriteFunc)(
    const void * buf,
    size_t       size,
    void *       opaque
);
```  
## Parameters  
**`buf` (`const void *`)**  

The outbound TLS message.  
###  
**`size` (`size_t`)**  

Size in bytes of `buf`.  
###  
**`opaque` (`void *`)**  

Pointer set via [`MTY_TLSHandshake`](MTY_TLSHandshake).  
###  
## Return value  
**`bool`**  

Return `true` on success, `false` on failure. Returning `false` will cause [`MTY_TLSHandshake`](MTY_TLSHandshake) to return [`MTY_ASYNC_ERROR`](MTY_Async).  
## See also  
[Module: TLS](TLS)  

