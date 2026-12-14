# Install the Microsoft SQL Server ODBC driver

On Ubuntu, the default action installs Driver 18, mssql-tools18 and unixODBC headers
from Microsoft's package repository for the runner's Ubuntu release. It checks
that unixODBC can find the driver. The runner needs curl and sudo.

```yaml
- uses: Yarden-zamir/install-mssql-odbc@main
```

For Driver 17 or another distribution, set `ODBC_VERSION` and `DISTRO`.
That path uses Python 3 and a pinned copy of Microsoft's installation instructions.
An explicit `DOCS_URL` overrides the installer for any distribution. Only use a
trusted URL because the runner executes the selected shell commands.
Set `REMOVE_EXITS` to `false` to keep standalone exit statements.

```yaml
- uses: Yarden-zamir/install-mssql-odbc@main
  with:
    ODBC_VERSION: '17'
    DISTRO: Debian
```

## example "Proof of concept connecting to SQL using pyodbc" using this action as setup
Taking the exact example from microsoft [here](https://learn.microsoft.com/en-us/sql/connect/python/pyodbc/step-3-proof-of-concept-connecting-to-sql-using-pyodbc?view=sql-server-ver16)
```yaml
      - uses: Yarden-zamir/install-mssql-odbc@main
      - run: pip install pyodbc
      - name: Connect 
        shell: python
        run: |
          import pyodbc 
          # Some other example server values are
          # server = 'localhost\sqlexpress' # for a named instance
          # server = 'myserver,port' # to specify an alternate port
          server = 'tcp:myserver.database.windows.net' 
          database = 'mydb' 
          username = 'myusername' 
          password = 'mypassword' 
          # ENCRYPT defaults to yes starting in ODBC Driver 18. It's good to always specify ENCRYPT=yes on the client side to avoid MITM attacks.
          cnxn = pyodbc.connect('DRIVER={ODBC Driver 18 for SQL Server};SERVER='+server+';DATABASE='+database+';ENCRYPT=yes;UID='+username+';PWD='+ password)
          cursor = cnxn.cursor()
      - name: Run query
        shell: python
        run: |
          #Sample select query
          cursor.execute("SELECT @@version;") 
          row = cursor.fetchone() 
          while row: 
              print(row[0])
              row = cursor.fetchone()
```
