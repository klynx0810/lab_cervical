from ultralytics import SAM

# Load a model
model = SAM("sam2.1_b.pt")

# Run inference with multiple point prompts (Provide the points coordinates for
# person area, ensuring that only the person is segmented in the entire image)
results = model("image.png",
                points=[[625, 651], [616, 779]])

results[0].show()  # Display results