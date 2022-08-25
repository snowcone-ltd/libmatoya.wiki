64-bit integer used for atomic operations.  

```C  
typedef struct {
    volatile int64_t value;
} MTY_Atomic64;
```  
## Members  
**`value` (`volatile int64_t`)**  

64-bit integer wrapped in a `struct` for alignment.  
###  
## See also  
[Module: Thread](Thread)  

