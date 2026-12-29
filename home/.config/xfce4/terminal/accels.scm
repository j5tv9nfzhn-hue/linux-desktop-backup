; xfce4-terminal accelerator overrides
; Ctrl+C is handled in the patched terminal widget: copies when text is selected,
; otherwise sends SIGINT (^C) to the running program.
; Ctrl+Shift+C: always copy; Ctrl+V: paste from clipboard
(gtk_accel_path "<Actions>/terminal-window/copy" "<Primary><Shift>c")
(gtk_accel_path "<Actions>/terminal-window/paste" "<Primary>v")
