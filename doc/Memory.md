Memory allocation and manipulation.  

These functions are mostly thin wrappers around C standard library functions that have platform differences. Additionally, functions like [`MTY_Alloc`](MTY_Alloc) wrap `calloc` but `abort()` on failure.  

### Functions  
| Name | Brief |  
| ---- | ----- |  
| [MTY_SecureZero](MTY_SecureZero) | Guarantee memory is zeroed without compiler interference. |  
| [MTY_Alloc](MTY_Alloc) | Allocate zeroed memory. |  
| [MTY_AllocAligned](MTY_AllocAligned) | Allocate zeroed aligned memory. |  
| [MTY_Free](MTY_Free) | Free allocated memory. |  
| [MTY_FreeAligned](MTY_FreeAligned) | Free aligned allocated memory. |  
| [MTY_SecureFree](MTY_SecureFree) | Guarantee allocated memory is zeroed before it is freed. |  
| [MTY_Realloc](MTY_Realloc) | Resize previously allocated memory. |  
| [MTY_Dup](MTY_Dup) | Duplicate a buffer. |  
| [MTY_Strdup](MTY_Strdup) | Duplicate a string. |  
| [MTY_Strcat](MTY_Strcat) | Append to a string. |  
| [MTY_VsprintfD](MTY_VsprintfD) | Dynamically format a string with a `va_list`. |  
| [MTY_SprintfD](MTY_SprintfD) | Dynamically format a string. |  
| [MTY_SprintfDL](MTY_SprintfDL) | Dynamically format a string and put the result in thread local storage. |  
| [MTY_Strcasecmp](MTY_Strcasecmp) | Case insensitive string comparison. |  
| [MTY_Strcasestr](MTY_Strcasestr) | Case insensitive substring search. |  
| [MTY_Strtok](MTY_Strtok) | Reentrant string tokenization. |  
| [MTY_Sort](MTY_Sort) | Stable qsort. |  
| [MTY_WideToMulti](MTY_WideToMulti) | Convert a wide character string to its UTF-8 equivalent. |  
| [MTY_WideToMultiD](MTY_WideToMultiD) | Dynamic version of [`MTY_WideToMulti`](MTY_WideToMulti). |  
| [MTY_WideToMultiDL](MTY_WideToMultiDL) | Thread local version of [`MTY_WideToMulti`](MTY_WideToMulti). |  
| [MTY_MultiToWide](MTY_MultiToWide) | Convert a UTF-8 string to its wide character equivalent. |  
| [MTY_MultiToWideD](MTY_MultiToWideD) | Dynamic version of [`MTY_MultiToWide`](MTY_MultiToWide). |  
| [MTY_MultiToWideDL](MTY_MultiToWideDL) | Thread local version of [`MTY_MultiToWide`](MTY_MultiToWide). |  
| [MTY_Swap16](MTY_Swap16) | Get the bytes of a 16-bit integer in reverse order. |  
| [MTY_Swap32](MTY_Swap32) | Get the bytes of a 32-bit integer in reverse order. |  
| [MTY_Swap64](MTY_Swap64) | Get the bytes of a 64-bit integer in reverse order. |  
| [MTY_SwapToBE16](MTY_SwapToBE16) | Get the big-endian representation of a native 16-bit integer. |  
| [MTY_SwapToBE32](MTY_SwapToBE32) | Get the big-endian representation of a native 32-bit integer. |  
| [MTY_SwapToBE64](MTY_SwapToBE64) | Get the big-endian representation of a native 64-bit integer. |  
| [MTY_SwapFromBE16](MTY_SwapFromBE16) | Get the native representation of a big-endian 16-bit integer. |  
| [MTY_SwapFromBE32](MTY_SwapFromBE32) | Get the native representation of a big-endian 32-bit integer. |  
| [MTY_SwapFromBE64](MTY_SwapFromBE64) | Get the native representation of a big-endian 64-bit integer. |  
### Function Typedefs  
| Name | Brief |  
| ---- | ----- |  
| [MTY_CompareFunc](MTY_CompareFunc) | Function called while running [`MTY_Sort`](MTY_Sort). |  
