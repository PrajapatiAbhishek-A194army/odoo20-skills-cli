# Environment setup

## Requirements (from `odoo/release.py` on 20.0)

- Python 3.12 (minimum) to 3.14 (maximum)
- PostgreSQL 16 or newer
- `pip install -r requirements.txt` in a virtual environment
- wkhtmltopdf for PDF reports (see the source install page for the version)
- `rtlcss` only for right-to-left languages

## Run from source

```bash
git clone --depth 1 -b 20.0 https://github.com/odoo/odoo.git
createuser -d -R -S $USER            # as the postgres superuser
python -m venv venv && . venv/bin/activate
pip install -r odoo/requirements.txt
python odoo/odoo-bin --addons-path=odoo/addons,custom -d dev -i base
```

Save options to a config file with `-c odoo.conf --save`. Keep custom modules outside the core tree.

## Development mode

- Server: `--dev=all` (`access,reload,qweb,xml`). See [CLI](19-cli-and-development-tools.md). Never in production.
- UI developer mode: add `?debug=1` to the URL; `?debug=assets` for unminified assets; `?debug=tests` for test assets.

Sources: [source install](https://www.odoo.com/documentation/20.0/administration/on_premise/source.html), [setup guide](https://www.odoo.com/documentation/20.0/developer/tutorials/setup_guide.html), [developer mode](https://www.odoo.com/documentation/20.0/applications/general/developer_mode.html), [release.py](https://github.com/odoo/odoo/blob/20.0/odoo/release.py).
