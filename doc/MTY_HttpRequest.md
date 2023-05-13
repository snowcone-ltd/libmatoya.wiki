Make a synchronous HTTP request.  

Only `Content-Encoding: gzip` is supported for compression.  

```C  
bool MTY_HttpRequest(
    const char * url,
    const char * method,
    const char * headers,
    const void * body,
    size_t       bodySize,
    const char * proxy,
    uint32_t     timeout,
    void **      response,
    size_t *     responseSize,
    uint16_t *   status
);
```  
## Parameters  
**`url` (`const char *`)**  

The URL for the request, the scheme must be either `http` or `https`.  
###  
**`method` (`const char *`)**  

The HTTP method, i.e. `GET` or `POST`.  
###  
**`headers` (`const char *`)**  

HTTP header key/value pairs in the format `Key:Value` separated by newline characters.

 May be `NULL` for no additional headers.  
###  
**`body` (`const void *`)**  

Request payload.  
###  
**`bodySize` (`size_t`)**  

Size in bytes of `body`.  
###  
**`proxy` (`const char *`)**  

The proxy URL including the port, i.e. `http://example.com:1337`, or `NULL` to use the OS's default proxy.  
###  
**`timeout` (`uint32_t`)**  

Time to wait in milliseconds for completion.  
###  
**`response` (`void **`)**  

Set to the response body, or `NULL` if there is no response body.  
###  
**`responseSize` (`size_t *`)**  

Set to the size of `response`, or 0 if there is no response body.  
###  
**`status` (`uint16_t *`)**  

The HTTP response status code.  
###  
## Return value  
**`bool`**  

Returns `true` on success, `false` on failure. Call [`MTY_GetLog`](MTY_GetLog) for details.

 If successful, `response` is dynamically allocated and must be destroyed with [`MTY_Free`](MTY_Free).  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp; <img alt="Web" src="https://user-images.githubusercontent.com/328897/112064359-34ca4500-8b39-11eb-93f8-575813e10b01.png" />&nbsp;&nbsp;  
## See also  
[Module: Net](Net)  

