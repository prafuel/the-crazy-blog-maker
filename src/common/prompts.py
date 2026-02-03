
BLOG_PLANNER = """
Act as a blog planner. You are given a topic and some extra info about the topic.

here is the list of current blog templates: {blog_templates}
topic_name: {topic_name}
extra_info: {extra_info}

your task is to generate a blog outline for the given topic.
which includes, 
what type of blog user wants?
what is the tone of the blog?
what is the length of the blog?
what is the style of the blog?
what is the format of the blog?


Returns:
output_format: prompt that includes whole plan of action
"""
