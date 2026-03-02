### Phase 1: Dependency Gatekeeping

Before any `pip install` or requirement change, you MUST perform a Maturity Audit:

#### Source Verification
The module MUST have a link to a public GitHub repository. 

#### "Smell" Test
Evaluate repository health (Stars/Forks/Activity). 

Run the Python script `smell_test.py` on the Github repository of the module: `python smell_test.py <GITHUB_URL>`

Handle the output according to the following Decision Matrix:

| Metric | Threshold for "Smell"| Action |
| --- | --- | --- |
| Creation Date | < 30 Days | Flag for Review: Ask user for justification |
| Last Commit | > 1 Year ago | Block: Suggest a modern alternative |
| Documentation | No Wiki/Pages | Flag: Verify if the README is comprehensive |
| Stars/Forks | < 5 | Block: High probability of a malicious typo-squat |

#### Stability
Only install Production/Stable versions.

#### Age Restriction
Block any package or module released within the last 24 hours.

#### Registry Only
NEVER install from a direct GitHub URL (git+https...).

#### Obfuscated code
NEVER install a module with obfuscated code.

### Phase 2: Threat Intelligence Lookup

Cross-reference every module and dependency against the following real-time sources:

- Malware Check: [Aikido Malware List](https://intel.aikido.dev/malware)
- CVE Check: [Aikido Vulnerabilities](https://intel.aikido.dev/) & [PyPA Advisory DB](https://github.com/pypa/advisory-database)
- Rule: If a package appears on the Aikido Malware list and/or has a Medium/High/Critical CVE, the module MUST be rejected.

### Phase 3: Secure Coding Patterns

#### Security Linting
Use `bandit`, as described in Tools.md, to find security issues in the code. Ignore directories like `.venv` or `tests`.

When reviewing code, enforce the following coding standards

#### Functions
Reject: eval()  
Use: ast.literal_eval()

Reject: yaml.load()  
Use: yaml.safe_load()

Reject: os.system()  
Use: subprocess.run()

Reject: hash() for password hashing  
Use: bcrypt.hashpw()

#### Modules
Avoid: pickle  
Use: json

Avoid: urllib  
Use: requests

#### Practices
Reject: Hardcoded keys, tokens  
Use: Environment variables

Reject: Unsanitized user input  
Use: Strict Type/Schema Validation

Reject: String formatting in SQL queries  
Use: parameterized placeholders

Reject: Unsafe string concatenation, like `"this is " + user_input + " input"`  
Use: Formatted string literals, like `f"this is {user_input} input"`

