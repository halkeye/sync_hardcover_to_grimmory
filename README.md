# sync_hardcover_to_grimmory

Simple script to pull down hardcover read status and import it into grimmory

## Running


### Quickstart (with uv)

```
uvx git+https://github.com/halkeye/sync_hardcover_to_grimmory
```

### Help

```
uvx git+https://github.com/halkeye/sync_hardcover_to_grimmory --help

usage: sync-hardcover-to-grimmory [-h] -l GRIMMORY_LOGIN -p GRIMMORY_PASSWORD -g GRIMMORY_BASE_URL -a HARDCOVER_API_TOKEN [-b BOOK_ID] [--verbose VERBOSE]

options:
  -h, --help            show this help message and exit
  -l, --grimmory-login GRIMMORY_LOGIN
                        Specify the login to access grimmory server [env var: GRIMMORY_USERNAME]
  -p, --grimmory-password GRIMMORY_PASSWORD
                        Specify the password to access grimmory server [env var: GRIMMORY_PASSWORD]
  -g, --grimmory-base-url GRIMMORY_BASE_URL
                        Specify the url to access grimmory server [env var: GRIMMORY_BASE_URL]
  -a, --hardcover-api-token HARDCOVER_API_TOKEN
                        Specify the api token to talk to hardcover [env var: HARDCOVER_API_TOKEN]
  -b, --book-id BOOK_ID
                        Single book id to process
  --verbose VERBOSE     Verbose

 In general, command-line values override environment variables which override defaults.

```
