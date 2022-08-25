Dispatch a function to the thread pool.  

```C  
uint32_t MTY_ThreadPoolDispatch(
    MTY_ThreadPool * ctx,
    MTY_AnonFunc     func,
    void *           opaque
);
```  
## Parameters  
**`ctx` (`MTY_ThreadPool *`)**  

An `MTY_ThreadPool`.  
###  
**`func` ([`MTY_AnonFunc`](MTY_AnonFunc))**  

Function executed on a thread in the pool.  
###  
**`opaque` (`void *`)**  

Passed to `func` when it is called.  
###  
## Return value  
**`uint32_t`**  

On success, the index of the scheduled thread which must be greater than 0. If there is no room left in the pool, 0 is returned. Call [`MTY_GetLog`](MTY_GetLog) for details.  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp;  
## See also  
[Module: Thread](Thread)  

