class Colors:
	dark_grey = (0, 0, 0)
	green = (32, 160, 32)
	red = (200, 0, 0)
	orange = (255, 160, 0)
	yellow = (237, 234, 4)
	purple = (160, 0, 160)
	cyan = (21, 204, 209)
	blue = (0, 0, 255)
	white = (255, 255, 255)
	dark_blue = (0, 0, 0)
	light_blue = (21, 204, 209)
	teal = (59, 230, 225)
	peach = (255, 229, 180)
	lavender = (230, 230, 250)
	dark_teal = (0, 128, 128)
	navy = (0, 48, 73)
	dark_bg = (10, 15, 20)
	off_white = (220, 220, 220)
	ocean_blue = (70, 130, 180)  # สีฟ้าทะเล
	

	@classmethod
	def get_cell_colors(cls):
		return [cls.dark_grey, cls.green, cls.red, cls.orange, cls.yellow, cls.purple, cls.cyan, cls.blue, cls.dark_teal]
