import pygame

pygame.init()

class Slider:
    def __init__(self, min_val:int, max_val:int, width:int, height:int, pos:tuple[int, int],
                filled_color, unfilled_color, knob_color, touch_color, font_color):
        
        self.val_range = (min_val, max_val)
        self.slider_val = min_val
        self.slider = pygame.Rect(*pos, width, height)
        self.filled_color = filled_color
        self.unfilled_color = unfilled_color   
        self.is_active = False
        self.font = pygame.font.Font(None, 30)
        self.font_color = font_color

        self.knob_color = {
            True  : touch_color,
            False : knob_color
        }
        self.knob_height = height + 14
        self.knob = pygame.Rect(pos[0], pos[1] - 7, 10, self.knob_height)
        self.filled_slider = pygame.Rect(*pos, self.knob.x - self.slider.x, height)

    def update_slider(self, mouse_pos, mouse_state):
        if self.knob.collidepoint(mouse_pos) and mouse_state[0] and not self.is_active:
            self.is_active = True
        if not self.knob.collidepoint(mouse_pos) and mouse_state[0] and self.is_active:
            self.knob.centerx = mouse_pos[0]  
        elif not (self.knob.collidepoint(mouse_pos) and mouse_state[0]) and self.is_active:
            self.is_active = False

        self.knob.centerx = mouse_pos[0] if self.is_active else self.knob.centerx
        if self.knob.x < self.slider.x:
            self.knob.x = self.slider.x
        elif self.knob.right > self.slider.right:
            self.knob.right = self.slider.right

        self.filled_slider.width = self.knob.x - self.slider.x
        self.slider_val = int(((self.val_range[1] - self.val_range[0]) / self.slider.w) * (self.knob.centerx - self.slider.x))
        self.slider_text = self.font.render(f"{self.slider_val}", True, self.font_color)

    def draw_slider(self, window):
        pygame.draw.rect(window, self.unfilled_color, self.slider, border_radius = 7)
        pygame.draw.rect(window, self.knob_color[self.is_active], self.knob, border_radius = 5)
        pygame.draw.rect(window, self.filled_color, self.filled_slider, border_radius = 7)
        window.blit(self.slider_text, (self.slider.x - self.slider_text.get_width() - 4, self.knob.y))
        
