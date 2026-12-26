import math
import gradio as gr


def parse(text: str):
    values = []
    for part in str(text).split(","):
        part = part.strip()
        if not part:
            continue

        number = float(part)
        if not math.isfinite(number):
            raise ValueError("Please enter finite numbers.")

        values.append(int(number) if number.is_integer() else number)

    return values


def calc(nums: str) -> dict:
    numbers = parse(nums)
    result = {"code": "TDSH-ADB1D1"}

    if numbers:
        result["count_even"] = sum(1 for number in numbers if number % 2 == 0)

    return result


demo = gr.Interface(
    fn=calc,
    inputs=gr.Textbox(
        label="Enter comma-separated numbers",
        placeholder="4,9,15,2"
    ),
    outputs=gr.JSON(label="Result"),
    api_name="calc",
    title="Even Number Counter",
    description="Enter numbers separated by commas to count the even numbers."
)

if __name__ == "__main__":
    demo.launch(server_name="0.0.0.0", server_port=10000)
