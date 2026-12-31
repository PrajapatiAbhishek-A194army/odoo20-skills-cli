# CLI

`odoo-bin [--addons-path=...] <command>`; default command is `server`.

Commands: `cloc, db, deploy, duplicate, genproxytoken, help, i18n, module, neutralize, obfuscate, populate, scaffold, server, shell, start, upgrade_code`.

| Option | Purpose |
|---|---|
| `-d`, `-c`, `--save` | database, config file, write config |
| `-i`, `-u`, `--reinit` | install, update, reinitialize |
| `--stop-after-init` | exit after init |
| `--test-enable`, `-t/--test-tags` | tests |
| `--with-demo` | demo data |
| `--dev=access,reload,qweb,xml` (`all`), `replica` | development |
| `--db_host`, `-r` | connection |
| `-p`, `--gevent-port`, `--proxy-mode`, `--db-filter` | serving |
| `--workers`, `--max-cron-threads`, `--limit-time-*` | processes |
| `--upgrade-path` | upgrade scripts |

Subcommands: `module {install,upgrade,uninstall,force-demo,list}`; `db {init,load,dump,duplicate,rename,drop}`. Run `odoo-bin <command> --help` for arguments.

SECURITY: `db drop`, `module uninstall` and `-u all` are destructive or heavy. Back up and ask before running them on real data.

Source: [CLI reference](https://www.odoo.com/documentation/20.0/developer/reference/cli.html); option list checked against `--help` on 20.0.
