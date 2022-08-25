Dynamically format a string and put the result in thread local storage.  

For more information, see `snprintf` from the C standard library.

 Warning: Be careful with your format string, if it is incorrect this function will have undefined behavior.  

```C  
const char *MTY_SprintfDL(
    const char * fmt,
    ...)         MTY_FMT(1,
    2
);
```  
## Parameters  
**`fmt` (`const char *`)**  

Format string.  
###  
**`MTY_FMT(1` (`...)`)**  

  
###  
**`2`**  

  
###  
## Return value  
**`const char *`**  

This function can not return `NULL`. It will call `abort()` on failure.

 This buffer is allocated in thread local storage and must not be freed.  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp; <img alt="Web" src="https://user-images.githubusercontent.com/328897/112064359-34ca4500-8b39-11eb-93f8-575813e10b01.png" />&nbsp;&nbsp;  
## See also  
[Module: Memory](Memory)  

