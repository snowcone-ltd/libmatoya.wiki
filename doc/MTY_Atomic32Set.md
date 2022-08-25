Set a 32-bit integer atomically.  

All atomic operations in `libmatoya` create a full memory barrier.  

```C  
void MTY_Atomic32Set(
    MTY_Atomic32 * atomic,
    int32_t        value
);
```  
## Parameters  
**`atomic` ([`MTY_Atomic32 *`](MTY_Atomic32))**  

An [`MTY_Atomic32`](MTY_Atomic32).  
###  
**`value` (`int32_t`)**  

Value to atomically set.  
###  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp;  
## See also  
[Module: Thread](Thread)  

