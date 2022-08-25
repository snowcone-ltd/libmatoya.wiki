Poll the asynchronous state of a thread in a pool.  

```C  
MTY_Async MTY_ThreadPoolPoll(
    MTY_ThreadPool * ctx,
    uint32_t         index,
    void **          opaque
);
```  
## Parameters  
**`ctx` (`MTY_ThreadPool *`)**  

An `MTY_ThreadPool`.  
###  
**`index` (`uint32_t`)**  

Thread index returned by [`MTY_ThreadPoolCreate`](MTY_ThreadPoolCreate).  
###  
**`opaque` (`void **`)**  

Thread state set via the `opaque` argument to [`MTY_ThreadPoolCreate`](MTY_ThreadPoolCreate).  
###  
## Return value  
**[`MTY_Async`](MTY_Async)**  

[`MTY_ASYNC_OK`](MTY_Async) means the request has finished and `opaque` has been set to the value originally passed via [`MTY_ThreadPoolDispatch`](MTY_ThreadPoolDispatch).

 [`MTY_ASYNC_DONE`](MTY_Async) means there is no thread running at `index`.

 [`MTY_ASYNC_CONTINUE`](MTY_Async) means the thread is still executing.  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp;  
## See also  
[Module: Thread](Thread)  

