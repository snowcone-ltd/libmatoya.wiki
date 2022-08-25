Special directories on the filesystem.  

| Name | Value | Details |  
| ---- | ----- | ------- |  
| `MTY_DIR_CWD` | `0` | The current working directory for the process.  
| `MTY_DIR_HOME` | `1` | The current user's home directory. On Windows this will usually be `%APPDATA%\Roaming`, and on Unix it will be `HOME`. On Android, `libmatoya` will set this to the app's External Files Directory.  
| `MTY_DIR_PROGRAMS` | `2` | The system's preferred programs directory. On Windows, usually `%ProgramFiles%`, and on Unix hard-coded to `/usr/bin`.  
| `MTY_DIR_GLOBAL_HOME` | `3` | The system's concept of a home directory shared by all users. On Unix this is the same as [`MTY_DIR_HOME`](MTY_Dir), on Windows this will be `%ProgramData`.  
## See also  
[Module: File](File)  

