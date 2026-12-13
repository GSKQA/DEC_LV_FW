import pytest
from page_object.common_page import CommonPage
from page_object.user_page import UserPage
from utilites import file_handling as fh
from utilites import logger as log

logger = log.setup_logger("test_users")

@pytest.mark.usefixtures("page")
class TestUsers:


    def test_create_user_with_mandatory_fields(self,page):
        """
        ************************************************************
        Author: Nagaraju B
        Creation Date: Dec 2026
        Purpose: This script will help us to create the user with mandatory fields
        ************************************************************
        """
        current_function_name = fh.get_function_name()
        try:
            logger.info(f"Staring Script - {current_function_name}")
            com = CommonPage(page)
            com.login_to_application()
            testdata = fh.read_test_data("Users",current_function_name)
            Username = testdata["Username"]+fh.get_timestamp()
            Password = testdata["Password"]
            access_level = None
            FirstName = testdata["FirstName"]+fh.get_timestamp()
            LastName = testdata["LastName"]+fh.get_timestamp()
            users = UserPage(page)
            create_user_scenario = testdata["create_user_scenario"]
            intResult = users.user_creation(Username,Password,access_level,FirstName,LastName,create_user_scenario)
            if intResult==1 :
                logger.info(f"User is created successfully - {Username}")
            else:
                msg = f"Failed to create the users - {Username}"
                logger.error(msg)
                raise AssertionError(msg)

            logger.info(f"Finished Script - {current_function_name}-SUCCESS")

        except Exception as ex:
            error_msg = f"{current_function_name} - Script is failed due to reason - {str(ex)}"
            logger.exception(error_msg)
            raise RuntimeError(error_msg) from ex

    def test_verify_error_msg_without_data(self, page):
        """
        ************************************************************
        Author: Nagaraju B
        Creation Date: Dec 2026
        Purpose: This script will help us to create the user with mandatory fields
        ************************************************************
        """
        current_function_name = fh.get_function_name()
        try:
            logger.info(f"Staring Script - {current_function_name}")
            com = CommonPage(page)
            com.login_to_application()
            testdata = fh.read_test_data("Users", current_function_name)
            Username = testdata["Username"]
            Password = testdata["Password"]
            access_level = None
            FirstName = testdata["FirstName"]
            LastName = testdata["LastName"]
            users = UserPage(page)
            create_user_scenario = testdata["create_user_scenario"]
            intResult = users.user_creation(Username, Password, access_level, FirstName, LastName, create_user_scenario)
            if intResult == 2:
                logger.info(f"User is not created for not providing anything - {Username}")
            else:
                msg = f"User is created - {Username}"
                logger.error(msg)
                raise AssertionError(msg)

            logger.info(f"Finished Script - {current_function_name}-SUCCESS")

        except Exception as ex:
            error_msg = f"{current_function_name} - Script is failed due to reason - {str(ex)}"
            logger.exception(error_msg)
            raise RuntimeError(error_msg) from ex

    def test_verify_error_msg_without_data_1(self, page):
        """
        ************************************************************
        Author: Nagaraju B
        Creation Date: Dec 2026
        Purpose: This script will help us to create the user with mandatory fields
        ************************************************************
        """
        current_function_name = fh.get_function_name()
        try:
            logger.info(f"Staring Script - {current_function_name}")
            com = CommonPage(page)
            com.login_to_application()
            testdata = fh.read_test_data("Users", current_function_name)
            Username = testdata["Username"]
            Password = testdata["Password"]
            access_level = None
            FirstName = testdata["FirstName"]
            LastName = testdata["LastName"]
            users = UserPage(page)
            create_user_scenario = testdata["create_user_scenario"]
            intResult = users.user_creation(Username, Password, access_level, FirstName, LastName, create_user_scenario)
            if intResult == 2:
                logger.info(f"User is not created for not providing anything - {Username}")
            else:
                msg = f"User is created - {Username}"
                logger.error(msg)
                raise AssertionError(msg)

            logger.info(f"Finished Script - {current_function_name}-SUCCESS")

        except Exception as ex:
            error_msg = f"{current_function_name} - Script is failed due to reason - {str(ex)}"
            logger.exception(error_msg)
            raise RuntimeError(error_msg) from ex


    def test_verify_error_msg_without_data_2(self, page):
        """
        ************************************************************
        Author: Nagaraju B
        Creation Date: Dec 2026
        Purpose: This script will help us to create the user with mandatory fields
        ************************************************************
        """
        current_function_name = fh.get_function_name()
        try:
            logger.info(f"Staring Script - {current_function_name}")
            com = CommonPage(page)
            com.login_to_application()
            testdata = fh.read_test_data("Users", current_function_name)
            Username = testdata["Username"]
            Password = testdata["Password"]
            access_level = None
            FirstName = testdata["FirstName"]
            LastName = testdata["LastName"]
            users = UserPage(page)
            create_user_scenario = testdata["create_user_scenario"]
            intResult = users.user_creation(Username, Password, access_level, FirstName, LastName, create_user_scenario)
            if intResult == 2:
                logger.info(f"User is not created for not providing anything - {Username}")
            else:
                msg = f"User is created - {Username}"
                logger.error(msg)
                raise AssertionError(msg)

            logger.info(f"Finished Script - {current_function_name}-SUCCESS")

        except Exception as ex:
            error_msg = f"{current_function_name} - Script is failed due to reason - {str(ex)}"
            logger.exception(error_msg)
            raise RuntimeError(error_msg) from ex


    def test_verify_error_msg_without_data_3(self, page):
        """
        ************************************************************
        Author: Nagaraju B
        Creation Date: Dec 2026
        Purpose: This script will help us to create the user with mandatory fields
        ************************************************************
        """
        current_function_name = fh.get_function_name()
        try:
            logger.info(f"Staring Script - {current_function_name}")
            com = CommonPage(page)
            com.login_to_application()
            testdata = fh.read_test_data("Users", current_function_name)
            Username = testdata["Username"]
            Password = testdata["Password"]
            access_level = None
            FirstName = testdata["FirstName"]
            LastName = testdata["LastName"]
            users = UserPage(page)
            create_user_scenario = testdata["create_user_scenario"]
            intResult = users.user_creation(Username, Password, access_level, FirstName, LastName, create_user_scenario)
            if intResult == 2:
                logger.info(f"User is not created for not providing anything - {Username}")
            else:
                msg = f"User is created - {Username}"
                logger.error(msg)
                raise AssertionError(msg)

            logger.info(f"Finished Script - {current_function_name}-SUCCESS")

            assert 1==3,"Validation is failed"

        except Exception as ex:
            error_msg = f"{current_function_name} - Script is failed due to reason - {str(ex)}"
            logger.exception(error_msg)
            raise RuntimeError(error_msg) from ex

