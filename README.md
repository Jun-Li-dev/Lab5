# Lab5
download the files then you can type one of these few following example commands into your terminal to test if it really works
Make sure all ports are public. Use the files that isn't in the flaskhttpserver folder.

curl -X POST -H "Content-Type: application/json" \
-d '{"name":"Alice","URI":"http://good.site.com"}' \
http://localhost:5000/add-subscriber

curl http://localhost:5000/list-subscribers

curl -X DELETE -H "Content-Type: application/json" \
-d '{"name":"Alice"}' \
http://localhost:5000/delete-subscriber

curl -X POST -H "Content-Type: application/json" \
-d '{"subject":"Server is live!"}' \
http://localhost:5000/publish

curl http://localhost:5000/
