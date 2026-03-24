# mcp-server-deploy

MCP server (stdio) for tools such as `add_two_numbers`. Use it from an MCP client **without cloning** by running the published console script from the GitHub repo with [uv](https://docs.astral.sh/uv/).

## Requirements

- [uv](https://docs.astral.sh/uv/installation/) installed and on your `PATH`
- A Python version that satisfies this package (see `requires-python` in `pyproject.toml`)

## MCP client configuration (GitHub only)

Add a server entry that runs **`uvx`** with **`--from`** pointing at this repository. `uvx` creates an isolated environment, installs the package from Git, and runs the `mcp-server` command.

```json
{
  "mcpServers": {
    "mcp-server-deploy": {
      "command": "uvx",
      "args": [
        "--from",
        "git+https://github.com/vipulaggar/mcpserverdeploy.git",
        "mcp-server"
      ]
    }
  }
}
```

Paste this into your client’s MCP config in the format it expects (for example Cursor’s MCP settings or another host’s JSON). Adjust the server key (`mcp-server-deploy`) if you like.

### Pin a branch or commit (optional)

To avoid tracking moving `HEAD`, append a ref to the URL:

- Branch: `git+https://github.com/vipulaggar/mcpserverdeploy.git@main`
- Commit: `git+https://github.com/vipulaggar/mcpserverdeploy.git@<full-commit-sha>`

Use the same URL (with or without `@ref`) in the second element of `args` after `"--from",`.

### Quick manual check

From a terminal (first run may download and build the package):

```bash
uvx --from git+https://github.com/vipulaggar/mcpserverdeploy.git mcp-server
```

The process waits on stdio; that is normal—your MCP client starts it and talks over the pipe.
