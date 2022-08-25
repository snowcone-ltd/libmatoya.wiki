Create an `MTY_ThreadPool` for asynchronously executing tasks.  

```C  
MTY_ThreadPool *MTY_ThreadPoolCreate(
    uint32_t maxThreads
);
```  
## Parameters  
**`maxThreads` (`uint32_t`)**  

Maximum number of threads that can be simultaneously executing.  
###  
## Return value  
**`MTY_ThreadPool *`**  

This function can not return `NULL`. It will call `abort()` on failure.

 The returned `MTY_ThreadPool` object must be destroyed with [`MTY_ThreadPoolDestroy`](MTY_ThreadPoolDestroy).  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp;  
## See also  
[Module: Thread](Thread)  

