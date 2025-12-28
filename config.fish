function run
    uv run src/main.py $argv
end

# Activate python env if any
if test -f venv/bin/activate.fish
    source venv/bin/activate.fish
    fish_add_path venv/bin
    return
end

if test -f .venv/bin/activate.fish
    source .venv/bin/activate.fish
    fish_add_path venv/bin
    return
end

echo "❌ No Python virtual environment found for fish shell (venv or .venv)" >&2
