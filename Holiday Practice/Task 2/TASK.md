
Use `Credentials.csv` and `leaked_credentials.txt` from the `Data` folder.
The supplied data contains 500 credential entries and 3,000 leaked credential
entries.

- `Credentials.csv`: `username,passwords,mfa`
  - `passwords` contains one to three passwords separated by `;`.
  - The first password is the current password.
  - `mfa` is either `True` or `False`.
- `leaked_credentials.txt`: `username,SHA256`
  - The hash is a SHA-256 hash of a leaked password.

## Checks

For every user, determine:

1. whether MFA must be enabled because it is currently disabled;
2. whether the current password matches an older password in the user's list;
3. whether the current password has empirical Shannon entropy below 60 bits;
4. whether the username and SHA-256 hash of the current password occur in the
   leaked credential file.

The first password in each password history is the current password. Only the
current password should be checked for low entropy and leaked credentials.
Older passwords are used only for the password-reuse check.

Calculate Shannon entropy as `-sum(count * log2(p))` over the characters
in the current password, where `p` is the character's frequency. The result
is in bits.

### Shannon entropy examples

For each password, count the number of occurrences of every character. For
each character, calculate `count / password_length` and then add
`-count * log2(probability)` to the total.

Example 1: `DontUseThePassword1`

- Password length: 19
- `o` and `e` occur 2 times each
- `s` occurs 3 times
- The other 12 characters occur once

```text
entropy = 12 * -log2(1/19)
        + 2 * -log2(2/19)
        + 2 * -log2(2/19)
        + 3 * -log2(3/19)
        = 71.9557 bits
```

Example 2: `Ah@#441asOlp=!mnoøQ`

- Password length: 19
- `4` occurs 2 times
- The other 17 characters occur once

```text
entropy = 17 * -log2(1/19)
        + 2 * -log2(2/19)
        = 78.7106 bits
```

Both examples meet the required minimum of 60 bits, so `Low_Entropy` should
be `False`. A password must have at least 60 bits to pass this check.

## Output

Write `credentials_results.csv` beside the program with this header:

`username,password,Tested,No_MFA,Password_Reused,Low_Entropy,Leaked_PW`

`Tested` must be `Failed` when at least one check is triggered and `OK`
otherwise. The remaining check columns contain `True` or `False`. Place all
failed rows before successful rows.

Also write `Report.txt` in this format:


Credentials Tested: 500
Has MFA:  HasMFA / Total | Percentage
Users with Reused Passwords: Reused / Total | Percentage
Passwords with Low Entropy: LowEnt / Total | Percentage
Leaked Passwords in use: LeakedPW / Total | Percentage


Replace each label with its calculated count and percentage. `Total` is the
number of credentials tested. Percentages should be shown with two decimal
places.


## Expected totals

When the supplied data is processed correctly, `credentials_results.csv`
should contain:

- 500 total entries
- 168 entries marked `Failed`
- 332 entries marked `OK`
- 15 entries with `Leaked_PW` set to `True`

The expected `Report.txt` values are:

Credentials Tested: 500
Has MFA: 400 / 500 | 80.00%
Users with Reused Passwords: 27 / 500 | 5.40%
Passwords with Low Entropy: 39 / 500 | 7.80%
Leaked Passwords in use: 15 / 500 | 3.00%


