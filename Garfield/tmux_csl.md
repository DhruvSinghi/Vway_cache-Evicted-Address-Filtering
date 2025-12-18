```SSH into your remote server```
# ssh username@remote.server.com

```Start a `tmux` session - `mysession` is just a name. Call it whatever you want```
# tmux new -s mysession

```Run your Python script```
# /bin/python3 /u/a/u/austinj/Documents/Benchmarks/spec17/SPEC/runSpecGar.py

```Detach from `tmux` safely. While the script is running, press```
# Ctrl-b  then  d
``` This detaches your terminal from the session — but the session keeps running in the background. Even if you log out of SSH or your connection dies```

```You’ll now see a regular shell again and can logout:```
# exit

# -----------------------------------------------------------------------------------------------

```Later: Reconnect & Resume - SSH back in:```
# ssh username@remote.server.com


```List all tmux sessions:```
# tmux ls

```Now reattach:```
# tmux attach -t mysession
```Back to exactly where you left off — script still running or completed, log still visible.```

# -----------------------------------------------------------------------------------------------

```To kill a tmux session:```
# tmux kill-session -t mysession