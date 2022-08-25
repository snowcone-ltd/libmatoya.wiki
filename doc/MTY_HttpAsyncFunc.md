Function that is executed on a thread after an HTTP response is received.  

If set, this callback allows you to intercept and modify an HTTP response before it is returned via [`MTY_HttpAsyncPoll`](MTY_HttpAsyncPoll). The advantage is that this function is executed on a thread so it can be parallelized.  

```C  
typedef void (*MTY_HttpAsyncFunc)(
    uint16_t code,
    void **  body,
    size_t * size
);
```  
## Parameters  
**`code` (`uint16_t`)**  

The HTTP response status code.  
###  
**`body` (`void **`)**  

A reference to the response. This value may be mutated by this function.  
###  
**`size` (`size_t *`)**  

A reference to the response size. This value may be mutated by this function.  
###  
## See also  
[Module: Net](Net)  

