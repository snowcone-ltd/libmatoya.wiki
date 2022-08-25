Restart the current process.  

For more information, see `execv` from the C standard library.  

```C  
bool MTY_RestartProcess(
    char * const * argv
);
```  
## Parameters  
**`argv` (`char * const *`)**  

Arguments to set up a call to `execv`. This is an array of strings that must have its last element set to `NULL`.  
###  
## Return value  
**`bool`**  

On success this function does not return, otherwise it returns `false`. Call [`MTY_GetLog`](MTY_GetLog) for details.  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp;  
## See also  
[Module: System](System)  

