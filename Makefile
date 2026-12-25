NAME = __main__.py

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
	@echo ""
	@echo "  make fclean ......... Delete the environment folder"
	@echo "  make evaluate ....... Evaluate all map files"

install:
	@uv sync

run:
	@uv run $(NAME) $(ARGS)

debug:
	@uv run --with-requirements $(NAME) python -m pdb $(NAME)

DIRS := .mypy_cache __pycache__ fly_in.egg-info .pytest_cache build dist .coverage htmlcov

clean:
	@$(foreach var,$(DIRS), find . -path '*/$(var)*' -delete;)
	@-find . -type f -name "*.pyc" -delete
	@echo $(RED)"Directory cleared."$(END)

lint:
	@-uv run flake8 . --exclude .git,.mypy_cache,.venv,__pycache__,tests
	@-uv run mypy . --warn-return-any --warn-unused-ignores \
		--ignore-missing-imports --disallow-untyped-defs \
		--check-untyped-defs

lint-strict:
	@-uv run flake8 . --exclude .git,.mypy_cache,.venv,__pycache__,tests
	@-uv run mypy . --strict --warn-return-any --warn-unused-ignores \
		--ignore-missing-imports --disallow-untyped-defs \
		--check-untyped-defs



fclean:
	@rm -rf .venv/
	@echo $(RED)"Environment cleared."$(END)

evaluate_all:
	@uv run $(NAME) -a -e --hide-drones
