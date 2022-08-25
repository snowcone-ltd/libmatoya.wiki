Create an `MTY_Thread` that executes asynchronously.  

```C  
MTY_Thread *MTY_ThreadCreate(
    MTY_ThreadFunc func,
    void *         opaque
);
```  
## Parameters  
**`func` ([`MTY_ThreadFunc`](MTY_ThreadFunc))**  

Function that executes on its own thread.  
###  
**`opaque` (`void *`)**  

Passed to `func` when it is called.  
###  
## Return value  
**`MTY_Thread *`**  

This function can not return `NULL`. It will call `abort()` on failure.

 The returned `MTY_Thread` must be destroyed with [`MTY_ThreadDestroy`](MTY_ThreadDestroy).  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp;  
## See also  
[Module: Thread](Thread)  

