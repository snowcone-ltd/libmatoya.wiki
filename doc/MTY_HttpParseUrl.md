Parse a URL into its components.  

```C  
bool MTY_HttpParseUrl(
    const char * url,
    char *       host,
    size_t       hostSize,
    char *       path,
    size_t       pathSize
);
```  
## Parameters  
**`url` (`const char *`)**  

URL to parse.  
###  
**`host` (`char *`)**  

Output hostname.  
###  
**`hostSize` (`size_t`)**  

Size in bytes of `host`.  
###  
**`path` (`char *`)**  

Output path.  
###  
**`pathSize` (`size_t`)**  

Size in bytes of `path`.  
###  
## Return value  
**`bool`**  

Returns `true` on success, `false` on failure. Call [`MTY_GetLog`](MTY_GetLog) for details.  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp; <img alt="Web" src="https://user-images.githubusercontent.com/328897/112064359-34ca4500-8b39-11eb-93f8-575813e10b01.png" />&nbsp;&nbsp;  
## See also  
[Module: Net](Net)  

