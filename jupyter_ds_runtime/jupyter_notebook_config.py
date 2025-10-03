c = get_config()
c.NotebookApp.password = u'argon2:$argon2id$v=19$m=10240,t=10,p=8$ZxtyXBpJaZoK3OqQlYL4iw$KOvZU1wA6hjLvxRQgm5vmmJzV0f6HJw5DK0p3pJkdD8'
c.NotebookApp.token = ''
c.NotebookApp.notebook_dir = '/home/jovyan/work'
c.NotebookApp.open_browser = False
