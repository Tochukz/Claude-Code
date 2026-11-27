# Setting up Hook
### Description 
This example sets up a hook that plays a sound (`gragon-studio-base.mp3`) after claude finished a task and hands control back to the user.  
For this to work, the claude session must be started inside this directory.  


### Setup 
The setup is done in the `.claude` directory, where you will find the hook script (`hooks/after_op.py`) and the claude `settings.json` file that sets up the event that triggers the hook.  

### Global Hook
To make the hook global so that it work in any directory where claude is opened, you can move the setup to the home claude directory `~/.claude`. 
You can copy the hooks to the home `~/.claude` folder and then update the `~/.claude/settings.json` file to setup the hook.  

### Testing the hook 
Just start claude in this directory  and then issue any prompt
```bash
$ claude 
> just testing my hook
```
It should product a sound after claude finish responding to your prompt.  

You will see the hook if you run the `/hooks` command.  
```bash
> /hooks
```