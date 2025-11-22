## Topics

[Architecture](/architecture)

[Refactoring](https://refactoring.com/)

[Agile](/agile.html)

[Delivery](/delivery.html)

[Microservices](/microservices)

[Data](/data)

[Testing](/testing)

[DSL](/dsl.html)

## about me

[About](/aboutMe.html)

[Books](/books)

[FAQ](/faq.html)

## content

[Videos](/videos.html)

[Content Index](/tags)

[Board Games](/articles/eurogames)

[Photography](/photos)

## Thoughtworks

[Home](https://thoughtworks.com/)

[Insights](https://thoughtworks.com/insights)

[Careers](https://thoughtworks.com/careers)

[Radar](https://thoughtworks.com/radar)

[Engineering](https://www.thoughtworks.com/engineering)

## follow

[RSS](/feed.atom)

[Mastodon](https://toot.thoughtworks.com/@mfowler)

[LinkedIn](https://www.linkedin.com/in/martin-fowler-com/)

[Bluesky](https://bsky.app/profile/martinfowler.com)

[X](https://www.twitter.com/martinfowler)

[BGG](https://boardgamegeek.com/blog/13064/martins-7th-decade)

# Service Stub

Removes dependence upon problematic services during testing.

WSDL

<!-- image -->

Enterprise systems often depend on access to third-party

services such as credit scoring, tax rate lookups, and pricing

engines. Any developer who has built such a system can speak to the

frustration of being dependent on resources completely out of his

control. Feature delivery is unpredictable, and as these services are

often remote reliability and performance can suffer as well.

At the very least these problems slow the development process.

Developers sit around waiting for the service to come back on line or

maybe put some hacks into the code to compensate for yet to be

delivered features. Much worse, and quite likely, such dependencies

will lead to times when tests can't execute. When tests can't run the

development process is broken.

Replacing the service during testing with a Service Stub that

runs locally, fast, and in memory improves your development

experience.

for more details go to [Chapter 18](https://learning.oreilly.com/library/view/patterns-of-enterprise/0321127420/ch18.html#ch18lev1sec10) of the online ebook at oreilly.com

<!-- image -->

This pattern is part of [Patterns of Enterprise Application Architecture](.)

David Rice

05 March 2003

## Topics

[Architecture](/architecture)

[Refactoring](https://refactoring.com/)

[Agile](/agile.html)

[Delivery](/delivery.html)

[Microservices](/microservices)

[Data](/data)

[Testing](/testing)

[DSL](/dsl.html)

## about me

[About](/aboutMe.html)

[Books](/books)

[FAQ](/faq.html)

## content

[Videos](/videos.html)

[Content Index](/tags)

[Board Games](/articles/eurogames)

[Photography](/photos)

## Thoughtworks

[Home](https://thoughtworks.com/)

[Insights](https://thoughtworks.com/insights)

[Careers](https://thoughtworks.com/careers)

[Radar](https://thoughtworks.com/radar)

[Engineering](https://www.thoughtworks.com/engineering)

## follow

[RSS](/feed.atom)

[Mastodon](https://toot.thoughtworks.com/@mfowler)

[LinkedIn](https://www.linkedin.com/in/martin-fowler-com/)

[Bluesky](https://bsky.app/profile/martinfowler.com)

[X](https://www.twitter.com/martinfowler)

[BGG](https://boardgamegeek.com/blog/13064/martins-7th-decade)