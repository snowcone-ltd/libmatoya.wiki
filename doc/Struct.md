Simple data structures.  

### Functions  
| Name | Brief |  
| ---- | ----- |  
| [MTY_HashCreate](MTY_HashCreate) | Create an `MTY_Hash` for key/value lookup. |  
| [MTY_HashDestroy](MTY_HashDestroy) | Destroy an `MTY_Hash`. |  
| [MTY_HashGet](MTY_HashGet) | Get a value from a hash by string key. |  
| [MTY_HashGetInt](MTY_HashGetInt) | Get a value from a hash by integer key. |  
| [MTY_HashSet](MTY_HashSet) | Set a value in a hash by string key. |  
| [MTY_HashSetInt](MTY_HashSetInt) | Set a value in a hash by integer key. |  
| [MTY_HashPop](MTY_HashPop) | Get and remove a value from a hash by string key. |  
| [MTY_HashPopInt](MTY_HashPopInt) | Get and remove a value from a hash by integer key. |  
| [MTY_HashGetNextKey](MTY_HashGetNextKey) | Iterate through string key/value pairs in a hash. |  
| [MTY_HashGetNextKeyInt](MTY_HashGetNextKeyInt) | Iterate through integer key/value pairs in a hash. |  
| [MTY_QueueCreate](MTY_QueueCreate) | Create an `MTY_Queue` for thread safe serialization. |  
| [MTY_QueueDestroy](MTY_QueueDestroy) | Destroy an `MTY_Queue`. |  
| [MTY_QueueGetLength](MTY_QueueGetLength) | Get the current number of items in the queue. |  
| [MTY_QueueGetInputBuffer](MTY_QueueGetInputBuffer) | Lock and retrieve the next available input buffer from the queue. |  
| [MTY_QueuePush](MTY_QueuePush) | Push and unlock the most recently acquired input buffer. |  
| [MTY_QueueGetOutputBuffer](MTY_QueueGetOutputBuffer) | Lock and retrieve the next available output buffer from the queue. |  
| [MTY_QueueGetLastOutputBuffer](MTY_QueueGetLastOutputBuffer) | Lock and retrieve the most recently pushed output buffer from the queue. |  
| [MTY_QueuePop](MTY_QueuePop) | Unlock the most recently acquired output buffer and mark it as empty. |  
| [MTY_QueuePushPtr](MTY_QueuePushPtr) | Push a pointer allocated by the caller to a queue. |  
| [MTY_QueuePopPtr](MTY_QueuePopPtr) | Pop a pointer allocated by the caller from a queue. |  
| [MTY_QueueFlush](MTY_QueueFlush) | Set all buffers in a queue as empty. |  
| [MTY_ListCreate](MTY_ListCreate) | Create an `MTY_List` for a flexibly sized array. |  
| [MTY_ListDestroy](MTY_ListDestroy) | Destroy an `MTY_List`. |  
| [MTY_ListGetFirst](MTY_ListGetFirst) | Get the first node in a list. |  
| [MTY_ListAppend](MTY_ListAppend) | Append an item to a list. |  
| [MTY_ListRemove](MTY_ListRemove) | Remove a node from a list and return its item. |  
### Structures  
| Name | Brief |  
| ---- | ----- |  
| [MTY_ListNode](MTY_ListNode) | Node in a linked list. |  
### Function Typedefs  
| Name | Brief |  
| ---- | ----- |  
| [MTY_FreeFunc](MTY_FreeFunc) | Function that frees resources you allocated within a data structure. |  
