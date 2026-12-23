# Cybersecurity log investigation

## Background

A university reports suspicious network activity. Your job is to turn two
untidy log files into a useful security overview and compare the activity with
a weekly risk feed.

Complete the work in `task 1.py`. Try to avoid specialised validation modules. The complete task can be solved with `import os`, strings, lists, dictionaries and basic Python functions. For these files, read one line at a time and split it at commas. The supplied values do not contain embedded commas.

The supplied log files are:

- `Data/traffic_log.txt`: `datetime,user,local_ip,visited`
- `Data/downloads.txt`: `datetime,user,local_ip,filename,sha256`
- `Data/week.csv`: `datetime,source,type,value,tags,reference`

`week.csv` is an exported TweetFeed risk feed.

## Part 1: clean and analyse the logs

Read both log files from `Data` line by line, remove the line ending, and split elements.
Validate each resulting record. A record should be ignored when:

- it does not contain the expected number of fields;
- a required value is missing;
- an IP address is not valid;
- a download SHA-256 value is not valid (not 64 hexadecimal characters)

All supplied datetime values are complete and valid. Students do not need to
validate or parse them.

For a traffic URL, analyse its host when calculating visits. For a bare domain
or IP address, use the value directly.

Your program must print:

- how many entries were omitted from each log;
- how many entries were ignored due to missing/invalid fields
- unique users;
- unique local IP addresses;
- the most visited host or IP in the traffic log, with its visit count;
- the user who downloaded the most files, with the number of downloads.

Treat the expected number of fields as a single reason: `wrong field count`.

## Part 2: isolate and match risk indicators

Read `Data/week.csv`. Isolate only these valid indicator types:

- URLs;
- IP addresses;
- SHA-256 hashes;

A URL must use `http://` or `https://` and have a host. IP addresses must contain
four numbers from 0 to 255. SHA-256 hashes must contain exactly 64 hexadecimal
characters. Report both the number of valid rows and the number of unique
lowercase values for every type.

For the supplied `week.csv`, these are the expected results:

| Indicator | Valid rows | Unique values 

| URL       | 892        | 855 
| IP        | 352        | 342 
| SHA-256   | 273        | 263 

Ignore every other indicator type in `week.csv`.

Cross-check the cleaned traffic and download records against the isolated risk
values:

- a visited URL can match a risk URL;
- a bare visited IP can match a risk IP;
- a download hash can match a risk SHA-256 value.

Treat a value as only one type. A URL remains a URL even when its host is an IP
address. For example, `http://203.0.113.45` must be matched against the URL
list.


Write each match to `matches.csv` with this structure:
indicator,datetime,user,indicator_type,source


Use `traffic` or `download` in the `source` column. Include one output row per
matched log record and indicator.

## Self-check for the supplied files

The logs should produce these summary results after cleaning:

- Traffic: 590 valid records, 10 omitted, 8 unique users, and 8 unique local IPs.
- Downloads: 590 valid records, 10 omitted, 7 unique users, and 7 unique local
  IPs.
- Most visited host: `portal.example.edu`, 179 times.
- Top downloader: `bob25`, with 255 files.
- Cross-check output: 112 rows in `matches.csv`.

One output row is added for each matching URL, IP or SHA-256 value.
The expected match totals are:

| Indicator | Matches |
| ---       | ---: |
| URL       | 28 |
| IP        | 28 |
| SHA-256   | 56 |

