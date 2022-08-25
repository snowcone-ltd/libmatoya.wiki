Dispatch an HTTP request to the global HTTP thread pool.  

```C  
void MTY_HttpAsyncRequest(
    uint32_t *   index,
    const char * host,
    uint16_t     port,
    bool         secure,
    const char * method,
    const char * path,
    const char * headers,
    const void * body,
    size_t       size,
    uint32_t     timeout,
    bool         image
);
```  
## Parameters  
**`index` (`uint32_t *`)**  

The thread index to dispatch the request on. This variable acts as a pseudo context as it should be initialized to 0, then is set to a new index internally. If a request is dispatched using an index already executing, the thread is automatically cleared and the new request is dispatched to a different thread.  
###  
**`host` (`const char *`)**  

Hostname.  
###  
**`port` (`uint16_t`)**  

Port. May be set to 0 to use either port 80 or 443 depending on the value of the `secure` argument.  
###  
**`secure` (`bool`)**  

If `true`, make an HTTPS request, otherwise HTTP.  
###  
**`method` (`const char *`)**  

The HTTP method, i.e. `GET` or `POST`.  
###  
**`path` (`const char *`)**  

Path to the resource.  
###  
**`headers` (`const char *`)**  

HTTP header key/value pairs in the format `Key:Value` separated by newline characters.

 May be `NULL` for no additional headers.  
###  
**`body` (`const void *`)**  

Request payload.  
###  
**`size` (`size_t`)**  

  
###  
**`timeout` (`uint32_t`)**  

Time the thread will wait in milliseconds for completion.  
###  
**`image` (`bool`)**  

Attempt to decompress an image response. If successful, the `size` argument supplied to [`MTY_HttpAsyncPoll`](MTY_HttpAsyncPoll) will be set to `width | height << 16`.  
###  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp; <img alt="Web" src="https://user-images.githubusercontent.com/328897/112064359-34ca4500-8b39-11eb-93f8-575813e10b01.png" />&nbsp;&nbsp;  
## See also  
[Module: Net](Net)  

