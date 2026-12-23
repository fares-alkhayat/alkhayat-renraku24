SELECT * FROM main_app_channel;
SELECT * FROM main_app_subchannel;
SELECT * FROM main_app_customuser;
SELECT * FROM main_app_topic;
SELECT * FROM main_app_discussion;
SELECT * FROM main_app_message;

ALTER TABLE main_app_message
ADD COLUMN message_created_timestamp DECIMAL NOT NULL
-- DEFAULT EXTRACT(EPOCH FROM NOW());

ALTER TABLE main_app_discussion
ADD COLUMN discussion_timestamp DECIMAL NOT NULL
-- DEFAULT EXTRACT(EPOCH FROM NOW());

ALTER TABLE main_app_topic
ADD COLUMN topic_timestamp DECIMAL NOT NULL
-- DEFAULT EXTRACT(EPOCH FROM NOW());

SELECT EXTRACT (EPOCH from TIMESTAMP with TIME ZONE '2026-12-15 22:57:14.428721+03');
SELECT EXTRACT (EPOCH from TIMESTAMP with TIME ZONE '2026-12-18 00:05:15.516488+03');


