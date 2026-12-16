docker run --rm --network none -e PYTHONPATH=/opt/sympy-git -v "$PWD":/s:ro --tmpfs /tmp:exec,size=1g root-cause-jail:latest "$@"
