Wait for a condition variable to be signaled with a timeout.  

```C  
bool MTY_CondWait(
    MTY_Cond *  ctx,
    MTY_Mutex * mutex,
    int32_t     timeout
);
```  
## Parameters  
**`ctx` (`MTY_Cond *`)**  

An `MTY_Cond` condition variable.  
###  
**`mutex` (`MTY_Mutex *`)**  

An `MTY_Mutex` that should be locked before the call to this function. When this function is called, the mutex will be unlocked while it is waiting, then the lock will be reacquired after this function returns.  
###  
**`timeout` (`int32_t`)**  

Time to wait in milliseconds for the condition variable to be signaled. A negative value will not timeout.  
###  
## Return value  
**`bool`**  

If signaled, returns `true`, otherwise `false` on timeout.  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp;  
## See also  
[Module: Thread](Thread)  

