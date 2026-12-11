NAME = fly-in.py

GREEN = "\033[0;32m"
RED   = "\033[0;31m"
END   = "\033[0m"

.PHONY: install run debug clean lint lint-strict build fclean

.DEFAULT: help

help:
	@echo "  make install ........ Install the project dependencies"
	@echo "  make run ............ Execute the main script"
	@echo "  make debug .......... Execute the main script in debug mode"
	@echo "  make clean .......... Delete the extra folders"
	@echo "  make lint ........... Examine the project with flake and mypy"
	@echo "  make build .......... Build the project"
	@echo ""
	@echo "  make fclean ......... Delete the virtual environment folder"

install:
	@uv sync

run:
	@uv run $(NAME) $(ARGS)

debug:
	@uv run --with-requirements $(NAME) python -m pdb $(NAME)

lint:
	@-flake8 . --exclude .git,.mypy_cache,.venv,__pycache__,tests
	@-mypy . --warn-return-any --warn-unused-ignores \
		--ignore-missing-imports --disallow-untyped-defs \
		--check-untyped-defs

lint-strict:
	@-flake8 . --exclude .git,.mypy_cache,.venv,__pycache__,tests
	@-mypy . --strict --warn-return-any --warn-unused-ignores \
		--ignore-missing-imports --disallow-untyped-defs \
		--check-untyped-defs

DIRS := .mypy_cache __pycache__ fly_in.egg-info .pytest_cache build dist .coverage htmlcov

clean:
	@$(foreach var,$(DIRS), find . -path '*/$(var)*' -delete;)
	@-find . -type f -name "*.pyc" -delete
	@echo $(RED)"Directory cleared."$(END)

build:
	@uv build

fclean:
	@rm -rf .venv/
	@echo $(RED)"Environment cleared."$(END)
