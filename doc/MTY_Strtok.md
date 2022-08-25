Reentrant string tokenization.  

For more information, see `strtok_r` from the C standard library.  

```C  
char *MTY_Strtok(
    char *       str,
    const char * delim,
    char **      saveptr
);
```  
## Parameters  
**`str` (`char *`)**  

The string to tokenize on the first call to this function. On subsequent calls, `NULL`. This string is mutated each time this function is called.  
###  
**`delim` (`const char *`)**  

A string of tokens that are used as delimiters, i.e. `" \t\r"` would tokenize around certain whitespace characters.  
###  
**`saveptr` (`char **`)**  

Should be set to `NULL` before the first call to this function. This pointer acts as a context variable.  
###  
## Return value  
**`char *`**  

See `strtok_r` from the C standard library for more information.  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp; <img alt="Web" src="https://user-images.githubusercontent.com/328897/112064359-34ca4500-8b39-11eb-93f8-575813e10b01.png" />&nbsp;&nbsp;  
## See also  
[Module: Memory](Memory)  

