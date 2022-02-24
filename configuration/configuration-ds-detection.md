
## \-dsnotifylevel

Set how this node should handle double-spend notification sending. The
options are: 0 Send no notifications, 1 Send notifications only for
standard transactions, 2 Send notifications for all transactions.
(default: 1)

## \-dsendpointfasttimeout=\<n\>

Timeout in seconds for high priority communications with a double-spend
reporting endpoint (default: 5)

## \-dsendpointslowtimeout=\<n\>

Timeout in seconds for low priority communications with a double-spend
reporting endpoint (default: 60)

## \-dsendpointslowrateperhour=\<n\>

The allowable number of timeouts per hour on a rolling basis to a
double-spend reporting endpoint before we temporarily assume that
endpoint is consistently slow and direct all communications for it to
the slow / low priority queue. Must be between 1 and 60 (default: 3)

## \-dsendpointskiplist=\<list of ips\>

A comma separated list of IP addresses for double-spend endpoints we
should skip sending notifications to. This can be useful if (for
example) we are running a mAPI node locally which will already be
receiving double-spend notification via ZMQ, then we don't need to also
send such notifications via HTTP.

## \-dsendpointmaxcount=\<n\>

Maximum number of endpoint IPs we will consider notifying per
transaction (default: 3)

## \-dsattempttxnremember=\<n\>

Limits the maximum number of previous double-spend transactions the node
remembers. Setting this high uses more memory and is slower, setting it
low increases the chances we may unnecessarily process and re-report
duplicate double-spent transactions (default: 1000)

## \-dsattemptnumfastthreads=\<n\>

Number of threads available for processing high priority double-spend
notifications. Note that each additional thread also requires a small
amount of disk space for serialising transactions to. (default: 2,
maximum: 64)

## \-dsattemptnumslowthreads=\<n\>

Number of threads available for processing low priority double-spend
notifications. Note that each additional thread also requires a small
amount of disk space for serialising transactions to. (default: 2,
maximum: 64)

## \-dsattemptqueuemaxmemory=\<n\>

Maximum memory usage for the queue of detected double-spend transactions
(default: 4096MB). The value may be given in megabytes or with unit (B,
kB, MB, GB). Miner ID database options:

## \-dsdetectedwebhookurl=\<url\>

URL of a webhook to notify on receipt of a double-spend detected P2P
message from another node. For example:
http://127.0.0.1/dsdetected/webhook

## \-dsdetectedwebhookmaxtxnsize=\<n\>

Maximum size of transaction to forward to the double-spend detected
webhook. For double-spent transactions above this size only the
transaction ID will be reported to the webhook (default: 100MB). The
value may be given in megabytes or with unit (B, kB, MB, GB).
