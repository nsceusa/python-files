import pygame, sys

class Player(pygame.sprite.Sprite):
	def __init__(self):
		super().__init__()
		self.image = pygame.Surface((40, 40))
		self.image.fill((240, 240, 240))
		self.rect = self.image.get_rect(center = (200,200))
		self.current_health = 100
		self.maxiumum_health = 500
		self.health_bar_length = 200
		self.health_ratio = self.maxiumum_health / self.health_bar_length
		
		self.target_health = 300
		self.health_change_speed = 5

	def update(self):
		self.basic_health()
		self.advanced_health()

	def get_damage(self, amount):
		if self.target_health > 0:
			self.target_health -= amount
		if self.target_health <= 0:
			self.target_health = 0
	
	def get_health(self, amount):
		if self.target_health < self.maxiumum_health:
			self.target_health += amount
		if self.target_health >= self.maxiumum_health:
			self.target_health = self.maxiumum_health

	def basic_health(self):
		pygame.draw.rect(screen, (255,0,0), (10,10, self.target_health / self.health_ratio, 25))
		pygame.draw.rect(screen, (255,255,255), (10,10, self.health_bar_length, 25), 4)

	def advanced_health(self):
		transition_width = 0
		transition_color = (255, 0 , 0)
		#made this a variable local to the function - intially set to the current health
		health_bar_rect = pygame.Rect(10, 45, self.current_health / self.health_ratio , 25)

		if self.current_health < self.target_health:
			#since health is increasing, we want the red bar to move and the green bar to slowly disappear
			#essentially the red bar grows and moves to the right while green shrinks
			#we slowly increase the health by the speed change
			self.current_health += self.health_change_speed
			#the transition width is different between the target health and the current health
			#make sure to subtract target health first since it is a higher value
			#it doesn't appear the rectangle works with negative values anymore
			transition_width = int((self.target_health - self.current_health) / self.health_ratio)
			#set the color to green
			transition_color = (0 , 160, 100)
			#the healthbar is set to the current health - which is slowly increasing and changing
			health_bar_rect = pygame.Rect(10, 45, self.current_health / self.health_ratio , 25)

		
		if self.current_health > self.target_health:
			#now health is decreasing - also by the change speed
			self.current_health -= self.health_change_speed
			#however, this time, the current health is a larger value, so we need to subtract
			#the current health from the target health to ensure we get a positive number
			#once again we get the transition width
			transition_width = int(((self.current_health - self.target_health)) / self.health_ratio)
			#then we set the transition color - yellow in this case
			transition_color = (255, 255, 0)
			#now the health bar needs to be set to the lower value right away- which is the target
			#the red bar should jump down and then the yellow bar should slowly shrink to meet it
			#in other words we don't want the health bar to move this time - so we set it to the 
			# target health NOT the current health
			health_bar_rect = pygame.Rect(10, 45, self.target_health / self.health_ratio , 25)
		
		#then we update the transition bar, ensuring it is always connected to the 
		#right side of the healthbar as well as drawing them to the screen.
		transition_bar_rect = pygame.Rect(health_bar_rect.right ,45, transition_width , 25)
		pygame.draw.rect(screen, transition_color, transition_bar_rect)
		pygame.draw.rect(screen, (255,0,0), health_bar_rect)
		
		#print(transition_bar_rect.width)
		pygame.draw.rect (screen, (255,255,255), (10, 45,self.health_bar_length, 25), 4)

pygame.init()
screen = pygame.display.set_mode((400,400))
clock = pygame.time.Clock()
player = pygame.sprite.GroupSingle(Player())

while True:
	for event in pygame.event.get():
		if event.type == pygame.QUIT:
			sys.exit()
			pygame.exit()
		if event.type == pygame.KEYDOWN:
			if event.key == pygame.K_UP:
				player.sprite.get_health(200)
		if event.type == pygame.KEYDOWN:
			if event.key == pygame.K_DOWN:
				player.sprite.get_damage(200)

	screen.fill((30,30,30))
	player.draw(screen)
	player.update()
	pygame.display.update()
	clock.tick(60)
