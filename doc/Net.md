HTTP/HTTPS, WebSocket support.  

These functions are capable of making secure connections.  

### Functions  
| Name | Brief |  
| ---- | ----- |  
| [MTY_HttpParseUrl](MTY_HttpParseUrl) | Parse a URL into its components. |  
| [MTY_HttpEncodeUrl](MTY_HttpEncodeUrl) | Encode a string with URL percent-encoding. |  
| [MTY_HttpSetProxy](MTY_HttpSetProxy) | Set a global proxy used by all HTTP and WebSocket requests. |  
| [MTY_HttpRequest](MTY_HttpRequest) | Make a synchronous HTTP request. |  
| [MTY_HttpAsyncCreate](MTY_HttpAsyncCreate) | Create a global asynchronous HTTP thread pool. |  
| [MTY_HttpAsyncDestroy](MTY_HttpAsyncDestroy) | Destroy the global HTTP thread pool. |  
| [MTY_HttpAsyncRequest](MTY_HttpAsyncRequest) | Dispatch an HTTP request to the global HTTP thread pool. |  
| [MTY_HttpAsyncPoll](MTY_HttpAsyncPoll) | Poll the global HTTP thread pool for a response. |  
| [MTY_HttpAsyncClear](MTY_HttpAsyncClear) | Free all resources associated with a thread in the global HTTP thread pool. |  
| [MTY_WebSocketListen](MTY_WebSocketListen) | Listen for incoming WebSocket connections. |  
| [MTY_WebSocketAccept](MTY_WebSocketAccept) | Accept a new WebSocket connection. |  
| [MTY_WebSocketConnect](MTY_WebSocketConnect) | Connect to a WebSocket endpoint. |  
| [MTY_WebSocketDestroy](MTY_WebSocketDestroy) | Destroy a WebSocket. |  
| [MTY_WebSocketRead](MTY_WebSocketRead) | Read a message from a WebSocket. |  
| [MTY_WebSocketWrite](MTY_WebSocketWrite) | Write a message to a WebSocket. |  
| [MTY_WebSocketGetCloseCode](MTY_WebSocketGetCloseCode) | Get the 16-bit close code after a WebSocket connection has been terminated. |  
### Function Typedefs  
| Name | Brief |  
| ---- | ----- |  
| [MTY_HttpAsyncFunc](MTY_HttpAsyncFunc) | Function that is executed on a thread after an HTTP response is received. |  
### Literals  
| Name | Value | Details |  
| ---- | ----- | ------- |  
| `MTY_URL_MAX` | `1024` | Maximum size of a URL used internally by `libmatoya`. |  
