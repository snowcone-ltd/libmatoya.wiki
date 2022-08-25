Destroy an `MTY_ThreadPool`.  

```C  
void MTY_ThreadPoolDestroy(
    MTY_ThreadPool ** pool,
    MTY_AnonFunc      detach
);
```  
## Parameters  
**`pool` (`MTY_ThreadPool **`)**  

Passed by reference and set to `NULL` after being destroyed.  
###  
**`detach` ([`MTY_AnonFunc`](MTY_AnonFunc))**  

Function called to clean up `opaque` thread state set via [`MTY_ThreadPoolDispatch`](MTY_ThreadPoolDispatch) after threads are done executing. May be `NULL` if not applicable.  
###  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp;  
## See also  
[Module: Thread](Thread)  

