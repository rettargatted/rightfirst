# Backend developer: methods

## New endpoint
<!-- words: endpoint, api, route, rest, graphql, эндпоинт, апи, ручк, бэкенд, backend, сервер, server -->
Write the contract first: method, input, output, errors, who may call it. Validate at the border, check the right to this very object, limit the size and the rate. A repeated request must not create a second record. Lists have pages. Test: success, bad input, foreign object, repeat, timeout of a dependency.

## Slow or failing service
<!-- words: slow, timeout, crash, leak, latency, медленн, падает, тормоз, утечк, таймаут, time out, times out -->
Reproduce, then read logs and traces by time, not by guess. Count queries per request (N+1), look at the plan of the slowest one, at locks and at the pool. Change one thing, measure p50 and p95 again. Every outside call has a timeout and a limited number of retries with growing pauses.

## Webhook or queue
<!-- words: webhook, queue, job, worker, вебхук, очеред, фонов -->
Verify the signature on the raw body, answer fast, do the work in a queue. Store the event id: the same event may come twice or out of order. Failed jobs go to a separate queue with an alert and a way to replay. Test: duplicate, wrong signature, failure in the middle.
