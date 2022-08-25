Create an `MTY_Mutex` for synchronization.  

A mutex can be locked by only one thread at a time. Other threads trying to take the same mutex will block until it becomes unlocked.  

```C  
MTY_Mutex *MTY_MutexCreate(void);
```  
## Return value  
**`MTY_Mutex *`**  

This function can not return `NULL`. It will call `abort()` on failure.

 The returned `MTY_Mutex` must be destroyed with [`MTY_MutexDestroy`](MTY_MutexDestroy).  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp;  
## See also  
[Module: Thread](Thread)  

