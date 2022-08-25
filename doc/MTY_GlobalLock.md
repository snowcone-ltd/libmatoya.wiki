Globally lock via an atomic.  

All atomic operations in `libmatoya` create a full memory barrier.

 Warning: There is a process wide maximum of `UINT8_MAX` global locks.

 The global lock should be statically initialized to zero.  

```C  
void MTY_GlobalLock(
    MTY_Atomic32 * lock
);
```  
## Parameters  
**`lock` ([`MTY_Atomic32 *`](MTY_Atomic32))**  

An [`MTY_Atomic32`](MTY_Atomic32).  
###  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp;  
## See also  
[Module: Thread](Thread)  

