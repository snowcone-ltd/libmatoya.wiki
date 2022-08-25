Wait until an `MTY_Thread` has finished executing then destroy it.  

Otherwise known as "joining" a thread.  

```C  
void *MTY_ThreadDestroy(
    MTY_Thread ** thread
);
```  
## Parameters  
**`thread` (`MTY_Thread **`)**  

Passed by reference and set to `NULL` after being destroyed.  
###  
## Return value  
**`void *`**  

The return value from `func` set via [`MTY_ThreadCreate`](MTY_ThreadCreate).  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp;  
## See also  
[Module: Thread](Thread)  

