<?php
if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    $data = json_decode(file_get_contents("php://input"), true);

    $message = $data['message'];
    $uppercase = $data['uppercase'];

    // Transformation : inverser
    $reversed = strrev($message);

    // Appeler Service C
    $url = "http://127.0.0.1:9003/stepC";
    $payload = json_encode([
        "message" => $reversed,
        "uppercase" => $uppercase,
        "reversed" => $reversed
    ]);

    $options = [
        "http" => [
            "header"  => "Content-type: application/json\r\n",
            "method"  => "POST",
            "content" => $payload
        ]
    ];
    $context = stream_context_create($options);
    $result = file_get_contents($url, false, $context);

    echo $result;
}
?>
