Poll the global HTTP thread pool for a response.  

```C  
MTY_Async MTY_HttpAsyncPoll(
    uint32_t   index,
    void **    response,
    size_t *   size,
    uint16_t * status
);
```  
## Parameters  
**`index` (`uint32_t`)**  

The thread index acquired in [`MTY_HttpAsyncRequest`](MTY_HttpAsyncRequest).  
###  
**`response` (`void **`)**  

Set to the response body, or `NULL` if there is no response body.  
###  
**`size` (`size_t *`)**  

Set to the response body size, or 0 if there is no response body.  
###  
**`status` (`uint16_t *`)**  

Set to the HTTP response status code.  
###  
## Return value  
**[`MTY_Async`](MTY_Async)**  

[`MTY_ASYNC_OK`](MTY_Async) means the request has finished and `response`, `size`, and `status` are valid. These values will remain valid until [`MTY_HttpAsyncClear`](MTY_HttpAsyncClear) is called on the thread index.

 [`MTY_ASYNC_DONE`](MTY_Async) means there is no request currently pending.

 [`MTY_ASYNC_CONTINUE`](MTY_Async) means the request is still in progress.

 [`MTY_ASYNC_ERROR`](MTY_Async) means an error has occurred. Call [`MTY_GetLog`](MTY_GetLog) for details.  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp; <img alt="Web" src="https://user-images.githubusercontent.com/328897/112064359-34ca4500-8b39-11eb-93f8-575813e10b01.png" />&nbsp;&nbsp;  
## See also  
[Module: Net](Net)  

