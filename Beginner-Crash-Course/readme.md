# Claude Code Beginner Crash Course: Claude Code In a Day
__By Eden Marco on Udemy__   

### Course Resources
__Course Useful Links:__  
* [Claude Code Official Documentation](https://code.claude.com/docs/en/overview)
* [Course Discord Server](https://discord.gg/GrbzSbnvFX)
* [Course Github Repository](https://github.com/emarco177/claude-code-crash-course)
* [Model Context Protocol (MCP) Official Documentation](https://modelcontextprotocol.io/docs/2026-07-28/getting-started/intro)
* [Cursor MCP Official Documentation](https://cursor.com/docs)  

## Section 2: Context Engineering

## Section 3: The GIST of Claude Code
__Starting a Claude project__  
1. Create you application project e.g NextJS project
```
$ npx create-next-app@latest
```
2. Run claude `/init` command to intialize claude code for the project
```
/init
```
This will skim the files in the project and start generating reflections for the project.  
Then it will create a `Claude.md` file to store context about the project.   
You can run `/init` command again and again as the project progresses and become more advanced.  
3. Add the playright MCP using claude CLI
```
$ claude mcp add playwright npx @playwright/mcp@latest -s user
```
You may add `-s user` flag for user scope so that it work for every instance of Claude code you open.
See [GitHub playwright-mcp](https://github.com/microsoft/playwright-mcp) and got to the Claude Code section.  
After that run the `/mcp` command on you claude CLI
```
$ claude
> /mcp
```
4. Run a prompt on claude CLI prompt
```
$ claude
> open browser tochukwu.co.za
```
Claude code should fire up the browser and open the website tochukwu.co.za

__Cursor Directory__  
A [cursor directory](https://cursor.directory/) is where we can find cursor roles.  
Cursor roles are a way we can provide extra content to cursor by providing it with some markdown with persona or AI coding assistant.  
Cursor directory can be use for claude code.  

__Plan mode__  
Use the plan mode to do readonly work, plan and research

__Resources__
* [system-prompts-and-models-of-ai-tools](https://github.com/x1xhlol/system-prompts-and-models-of-ai-tools)


### Useful Slash Commands
Slash Commands | Use
---------------|-------
`/init `       | Generate or memory file, (`Claude.md`) in the project
`/mcp `        | List and manage MCPs servers configures for you installation
`/security-review` | Security review
`/code-review` | Code review
`/plan`        | Enable plan mode
`/clear`       | Clear history and context
`/compact`     | Clear history but keep context summary
`/list-agents` | List subagent and teammates
`/config`      | The Claude code settings
`/hooks`       | View hooks
`/memory`      | To list Claude's  memories index and files
`/rewind`      | Restore earlier code, conversation, or both


## Section 4: Getting Started with Claude Code - A Tour of Essential Commands
__Setting up Hook__  
1. Setup a Python virtual environment
```
$ mkdir hook-setup
$ cd hook-setup
$ uv init
```

__Claude Memory__  
Claude memory is the `CLAUDE.md` file that is used as base context for you `claude` operations.  
There are three primary places where memory files are stored
1. Project memory - `./CLAUDE.md` in your project
2. Project memory (local) - Gitignored `./CLAUDE.local.md` in your project
3. User memory - in home directory `~/.claude/CLAUDE.MD`
