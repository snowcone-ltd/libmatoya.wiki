Compare two 64-bit values and if the same, atomically set to a new value.  

All atomic operations in `libmatoya` create a full memory barrier.  

```C  
bool MTY_Atomic64CAS(
    MTY_Atomic64 * atomic,
    int64_t        oldValue,
    int64_t        newValue
);
```  
## Parameters  
**`atomic` ([`MTY_Atomic64 *`](MTY_Atomic64))**  

An [`MTY_Atomic64`](MTY_Atomic64).  
###  
**`oldValue` (`int64_t`)**  

Value to compare against the atomic.  
###  
**`newValue` (`int64_t`)**  

Value the atomic is set to if `oldValue` matches the atomic.  
###  
## Return value  
**`bool`**  

If the atomic is set to `newValue`, returns `true`, otherwise `false`.  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp;  
## See also  
[Module: Thread](Thread)  

