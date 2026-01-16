import time
from pages.auth_page import AuthPage
from pages.home_page import HomePage
from pages.video_page import VideoPage

def test_auth_proweb(driver):
    driver.get("https://my.proweb.uz/log-in?q=/home")
    auth_page = AuthPage(driver)
    auth_page.enter_phone_number("998901646095")
    time.sleep(1)
    auth_page.click_btn_login()
    time.sleep(2)
    auth_page.enter_password("00000000")
    time.sleep(1)
    auth_page.click_btn_password()
    time.sleep(2)
    try:
        auth_page.click_btn_session()
        time.sleep(1)
        auth_page.click_btn_finish()
        time.sleep(3)
    except:
        pass

    video_page = VideoPage(driver)
    video_page.click_group_card()
    time.sleep(2)
    video_page.click_navbar_lesson()
    time.sleep(2)
    video_page.click_vid_open()
    time.sleep(2)

    try:
        video_page.click_vid_stars()
        time.sleep(2)
        video_page.click_stars_send()
        time.sleep(2)
    except:
        pass

    video_page.click_vid_play()
    time.sleep(2)
    video_page.click_btn_fullscreen()
    time.sleep(2)
    video_page.click_pause()
    time.sleep(2)
    video_page.click_btn_minimize()
    time.sleep(2)


    # homework_page = HomeWorkPage(driver)
    # homework_page.click_group_card()
    # time.sleep(3)
    # # homework_page.click_navbar_hw()
    # # time.sleep(2)
    # # homework_page.click_check_hw()
    # # time.sleep(3)
    # # homework_page.click_task_btn()
    # # time.sleep(3)
    # # homework_page.enter_comment_input("Testing automatization")
    # # time.sleep(1)
    # # homework_page.click_send_btn()
    # # time.sleep(3)


    home_page = HomePage(driver)
    # home_page.click_vid_instruction()
    # time.sleep(3)
    # home_page.click_btn_fullscreen()
    # time.sleep(5)
    # home_page.click_pause()
    # home_page.click_btn_minimize()
    # time.sleep(3)
    home_page.click_avatar()
    time.sleep(3)
    home_page.click_btn_exit()
    time.sleep(3)
    home_page.click_btn_exit_confirm()
    time.sleep(3)