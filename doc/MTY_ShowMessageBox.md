Show a simple message box with a title and formatted string.  

Warning: Be careful with your format string, if it is incorrect this function will have undefined behavior.  

```C  
void MTY_ShowMessageBox(
    const char * title,
    const char * fmt,
    ...)         MTY_FMT(2,
    3
);
```  
## Parameters  
**`title` (`const char *`)**  

Title of the message box.  
###  
**`fmt` (`const char *`)**  

Format string for the body of the message box.  
###  
**`MTY_FMT(2` (`...)`)**  

  
###  
**`3`**  

  
###  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp;  
## See also  
[Module: Dialog](Dialog)  

