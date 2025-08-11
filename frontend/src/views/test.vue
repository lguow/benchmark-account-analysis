<template>
    <div>
            <div id="root">
                <div class="flow-web-root-outlet">
                    <div class="container-7axYER">
                        <div style="display: none;"><a href="https://www.doubao.com/download/desktop">下载豆包桌面端</a><a
                                href="https://www.doubao.com/browser-extension/landing">安装豆包AI插件</a></div>
                        <div class="hidden flow-web-ext-bridge-ready"></div>
                        <div id="chat-route-layout" data-testid="chat-route-layout"
                            class="w-full h-full flex overflow-hidden bg-s-color-bg-body">
                            <div class="flex-1 flex relative main-with-nav-qlflaM">
                                <nav data-testid="chat_route_layout_leftside_nav"
                                    class="left-side-FUs9jX transition-transform duration-500 left-side-sm-fixed-msV8km"
                                    style="transform: translateX(var(--translate-direction, -100%));">
                                    <aside data-testid="chat_siderbar" class="sidebar-UeSlOl collapsed-Xorh_w"
                                        sidebar-visible="false">
                                        <div class="flex flex-col h-full select-none">
                                            <div class="!px-12">
                                                <div class="thread-creation-CThjxH box-border rounded-12 mt-16 mb-6 h-40"
                                                    data-testid="create_conversation_button" data-disabled="false">
                                                    <div class="flex items-center"><button
                                                            class="flex items-center justify-center p-0 w-24 h-24 text-14 font-medium bg-transparent rounded-12 border-none"><span
                                                                role="img"
                                                                class="semi-icon semi-icon-default icon-Hucjje"><svg
                                                                    xmlns="http://www.w3.org/2000/svg" width="1em"
                                                                    height="1em" fill="none" viewBox="0 0 24 24">
                                                                    <path fill="currentColor"
                                                                        d="M12 2a1 1 0 0 0-1 1v8H3a1 1 0 1 0 0 2h8v8a1 1 0 1 0 2 0v-8h8a1 1 0 1 0 0-2h-8V3a1 1 0 0 0-1-1">
                                                                    </path>
                                                                </svg></span></button>
                                                        <div
                                                            class="text-creation-XZOOrB text-14 font-semibold leading-22 select-none grow flex-1 ml-6">
                                                            新对话</div>
                                                    </div><span role="img"
                                                        class="semi-icon semi-icon-default short-cut-h4NtnU"><svg
                                                            xmlns="http://www.w3.org/2000/svg" width="29" height="14"
                                                            fill="none" viewBox="0 0 29 14">
                                                            <path fill="currentColor"
                                                                d="M2.3 13.797q-1.03 0-1.563-.524-.522-.523-.523-1.554V2.664q0-1.031.523-1.555Q1.27.586 2.3.586h9.031q1.04 0 1.563.531.531.525.531 1.547v9.055q0 1.016-.531 1.547-.524.53-1.563.53zm.016-.742h9q.648 0 1.007-.352.36-.343.36-1.023V2.703q0-.68-.36-1.023-.36-.352-1.007-.352h-9q-.665 0-1.016.352-.344.344-.344 1.023v8.977q0 .68.344 1.023.351.352 1.016.352m2.922-6.766h-.766q-.586 0-1.016-.422a1.4 1.4 0 0 1-.422-1.015q0-.594.422-1.016t1.016-.422 1.015.422.422 1.016v.773h1.782v-.773q0-.594.414-1.016.421-.422 1.015-.422t1.016.422q.43.422.43 1.016 0 .586-.43 1.015-.422.422-1.016.422h-.765V8.07h.765q.594 0 1.016.422.43.422.43 1.008 0 .594-.43 1.016-.422.421-1.016.422-.594 0-1.015-.422A1.4 1.4 0 0 1 7.69 9.5v-.773H5.909V9.5q0 .594-.421 1.016-.423.421-1.016.422-.594 0-1.016-.422A1.38 1.38 0 0 1 3.034 9.5q0-.586.422-1.008a1.4 1.4 0 0 1 1.016-.422h.765zm.671 1.781h1.782V6.281H5.909zM4.472 5.633h.765v-.781a.74.74 0 0 0-.226-.54.7.7 0 0 0-.54-.234.75.75 0 0 0-.546.227.75.75 0 0 0-.227.547q0 .32.227.554a.75.75 0 0 0 .547.227m4.648 0a.75.75 0 0 0 .547-.227.76.76 0 0 0 .235-.554.73.73 0 0 0-.235-.547.75.75 0 0 0-.547-.227.72.72 0 0 0-.539.234.74.74 0 0 0-.226.54v.78zM4.472 8.719a.73.73 0 0 0-.547.234.75.75 0 0 0-.227.547q0 .32.227.547a.75.75 0 0 0 .547.226.72.72 0 0 0 .539-.226.76.76 0 0 0 .226-.547v-.781zm4.648 0h-.765V9.5q0 .312.226.547.226.226.54.226a.75.75 0 0 0 .546-.226.73.73 0 0 0 .235-.547.73.73 0 0 0-.235-.547.73.73 0 0 0-.547-.234m8.549 5.078q-1.032 0-1.563-.524-.523-.523-.523-1.554V2.664q0-1.031.523-1.555.531-.523 1.563-.523H26.7q1.039 0 1.563.531.53.525.53 1.547v9.055q0 1.016-.53 1.547-.524.53-1.563.53zm.015-.742h9q.65 0 1.008-.352.36-.343.36-1.023V2.703q0-.68-.36-1.023-.36-.352-1.008-.352h-9q-.663 0-1.015.352-.344.344-.344 1.023v8.977q0 .68.344 1.023.352.352 1.015.352m2.578-2.547a.35.35 0 0 1-.265-.11.42.42 0 0 1-.102-.296V4.195a.42.42 0 0 1 .102-.297.35.35 0 0 1 .265-.109q.18 0 .282.11a.42.42 0 0 1 .101.296v2.977h.032l3.195-3.227a.6.6 0 0 1 .148-.117.35.35 0 0 1 .172-.039q.141 0 .242.094a.3.3 0 0 1 .102.226q0 .078-.031.149a.4.4 0 0 1-.086.125l-2.274 2.305 2.47 3.156a1 1 0 0 1 .077.148.3.3 0 0 1 .04.156q0 .157-.11.258a.35.35 0 0 1-.258.102.36.36 0 0 1-.187-.047.6.6 0 0 1-.165-.156l-2.414-3.117-.953.976v1.938a.42.42 0 0 1-.101.296.36.36 0 0 1-.282.11">
                                                            </path>
                                                        </svg></span>
                                                </div>
                                            </div>
                                            <div class="flex-1 relative min-h-0"
                                                style="--sidebar-header-height: 62px; --sidebar-bottom-height: 46px;">
                                                <div class="chat-scroll-content-eEgoXU container-VDAC9d simple-chat-list-xMSYG1"
                                                    style="" data-testid="chat_list_wrapper">
                                                    <div class="shrink min-h-0 flex flex-col">
                                                        <div data-testid="scroll_view"
                                                            class="scroll-view-XcV8YY chat-scroll-view-QxZNdT">
                                                            <div class="content-t1_P48">
                                                                <div class="scrollable-LNO7hx show-scrollbar-ghFI1k">
                                                                    <div
                                                                        class="children-wrapper-Ck8u3i children-wrapper">
                                                                        <div class="chat-scroll-content-yEO7ns chat-scroll-content-webkit-KHQnKw"
                                                                            style="padding-top: 0px; padding-right: calc(12px - var(--scrollbar-width)); padding-bottom: 0px; padding-left: 0px;">
                                                                            <div class="w-full mb-8 flex flex-col gap-2"
                                                                                data-testid="sidebar-skills">
                                                                                <div role="button" tabindex="0"
                                                                                    aria-disabled="true"
                                                                                    aria-roledescription="draggable"
                                                                                    aria-describedby="DndDescribedBy-0"
                                                                                    class="relative">
                                                                                    <div class="section-YNwCJ1"
                                                                                        data-testid="skill-page-item-4"
                                                                                        position="0"><span><a
                                                                                                draggable="false"
                                                                                                class="section-item-a3Yv28 nav-link-niM1IA"
                                                                                                href="/chat/search"><span
                                                                                                    role="img"
                                                                                                    class="semi-icon semi-icon-default text-16 p-2"><svg
                                                                                                        xmlns="http://www.w3.org/2000/svg"
                                                                                                        width="1em"
                                                                                                        height="1em"
                                                                                                        fill="none"
                                                                                                        viewBox="0 0 24 24">
                                                                                                        <path
                                                                                                            fill="currentColor"
                                                                                                            fill-rule="evenodd"
                                                                                                            d="M17.809 10.109c.26 0 .453-.188.49-.435.23-1.373.433-2.078.869-2.515.435-.436 1.137-.638 2.502-.868.25-.03.448-.23.448-.492a.49.49 0 0 0-.45-.491c-1.363-.232-2.065-.434-2.5-.87-.436-.438-.638-1.142-.869-2.513a.49.49 0 0 0-.49-.438.5.5 0 0 0-.494.436c-.23 1.372-.432 2.077-.868 2.514-.435.437-1.135.64-2.498.871a.49.49 0 0 0-.453.492c0 .266.204.458.45.49 1.366.23 2.066.428 2.501.862.436.435.638 1.14.869 2.524a.5.5 0 0 0 .493.433m.37 7.16a9.06 9.06 0 0 0 2.023-5.721c-.601.25-1.25.41-1.93.46a7.185 7.185 0 1 1-6.532-7.62c.153-.658.41-1.277.753-1.837a9.101 9.101 0 1 0 4.33 16.073l3.615 3.613a.954.954 0 0 0 1.348-.006.954.954 0 0 0 .007-1.348z"
                                                                                                            clip-rule="evenodd">
                                                                                                        </path>
                                                                                                    </svg></span>
                                                                                                <div
                                                                                                    class="flex items-center justify-between w-full">
                                                                                                    <div class="section-item-title-AQqE5v title-bt78aP"
                                                                                                        title="AI 搜索">AI
                                                                                                        搜索</div>
                                                                                                </div>
                                                                                            </a></span></div>
                                                                                </div>
                                                                                <div role="button" tabindex="0"
                                                                                    aria-disabled="true"
                                                                                    aria-roledescription="draggable"
                                                                                    aria-describedby="DndDescribedBy-0"
                                                                                    class="relative">
                                                                                    <div class="section-YNwCJ1"
                                                                                        data-testid="skill-page-item-2"
                                                                                        position="1"><span><a
                                                                                                draggable="false"
                                                                                                class="section-item-a3Yv28 nav-link-niM1IA sidebar-application-Axnrgt"
                                                                                                href="/chat/write"><span
                                                                                                    role="img"
                                                                                                    class="semi-icon semi-icon-default text-16 p-2"><svg
                                                                                                        xmlns="http://www.w3.org/2000/svg"
                                                                                                        width="1em"
                                                                                                        height="1em"
                                                                                                        fill="none"
                                                                                                        viewBox="0 0 24 24">
                                                                                                        <path
                                                                                                            fill="currentColor"
                                                                                                            fill-rule="evenodd"
                                                                                                            d="M5.122 8.242a.356.356 0 0 0 .355-.315c.167-.994.313-1.504.63-1.82.314-.316.822-.463 1.81-.63a.36.36 0 0 0 .325-.355.356.356 0 0 0-.325-.356c-.988-.167-1.496-.314-1.81-.63-.317-.316-.463-.826-.63-1.819A.356.356 0 0 0 5.122 2a.36.36 0 0 0-.357.316c-.167.993-.313 1.503-.629 1.82-.315.316-.822.463-1.808.63A.356.356 0 0 0 2 5.122c0 .193.147.332.326.356.988.166 1.496.31 1.81.624.316.314.462.825.63 1.826.029.178.17.314.356.314m14.42-2.05-2.383-2.383-1.229 1.23 2.382 2.382zm-2.49 2.49L14.668 6.3l-9.476 9.475 2.383 2.382zm1.368-6.134 2.383 2.382a1.784 1.784 0 0 1 0 2.523L8.655 19.6a1.8 1.8 0 0 1-.99.502l-4.017.618a.892.892 0 0 1-1.017-1.017l.618-4.017c.057-.375.233-.722.501-.99L15.898 2.548a1.783 1.783 0 0 1 2.522 0m.98 19.111a.46.46 0 0 1-.456.405.466.466 0 0 1-.459-.403c-.215-1.289-.403-1.945-.808-2.35-.405-.403-1.057-.587-2.328-.802a.464.464 0 0 1-.419-.456c0-.245.184-.434.422-.458 1.268-.215 1.92-.404 2.325-.81s.593-1.063.808-2.34a.466.466 0 0 1 .46-.407c.243 0 .421.176.456.408.214 1.276.402 1.932.808 2.339.406.406 1.058.595 2.328.81a.46.46 0 0 1 .419.458c0 .243-.185.43-.418.457-1.27.214-1.923.402-2.329.808-.405.407-.594 1.063-.808 2.341"
                                                                                                            clip-rule="evenodd">
                                                                                                        </path>
                                                                                                    </svg></span>
                                                                                                <div
                                                                                                    class="flex items-center justify-between w-full">
                                                                                                    <div class="section-item-title-AQqE5v title-bt78aP"
                                                                                                        title="打开豆包文档">
                                                                                                        帮我写作</div>
                                                                                                </div>
                                                                                            </a></span></div>
                                                                                </div>
                                                                                <div role="button" tabindex="0"
                                                                                    aria-disabled="true"
                                                                                    aria-roledescription="draggable"
                                                                                    aria-describedby="DndDescribedBy-0"
                                                                                    class="relative">
                                                                                    <div class="section-YNwCJ1"
                                                                                        data-testid="skill-page-item-16"
                                                                                        position="2"><span><a
                                                                                                draggable="false"
                                                                                                class="section-item-a3Yv28 nav-link-niM1IA"
                                                                                                href="/chat/coding"><span
                                                                                                    role="img"
                                                                                                    class="semi-icon semi-icon-default text-16 p-2"><svg
                                                                                                        xmlns="http://www.w3.org/2000/svg"
                                                                                                        width="1em"
                                                                                                        height="1em"
                                                                                                        fill="none"
                                                                                                        viewBox="0 0 24 24">
                                                                                                        <path
                                                                                                            fill="currentColor"
                                                                                                            fill-rule="evenodd"
                                                                                                            d="M13.113 2.266a.936.936 0 0 1 .797 1.057l-2.476 17.614a.936.936 0 0 1-1.854-.26l2.476-17.615a.936.936 0 0 1 1.057-.796M6.811 6.744a.936.936 0 0 1 0 1.324l-3.55 3.55 3.55 3.551a.936.936 0 1 1-1.324 1.324l-4.213-4.212a.936.936 0 0 1 0-1.325l4.213-4.212a.936.936 0 0 1 1.324 0m15.447 4.213c.357.356.365.93.025 1.297a6.05 6.05 0 0 0-2.377-1.001l-3.185-3.185a.936.936 0 1 1 1.324-1.324zm-3.47 10.491a.48.48 0 0 0 .48-.425c.225-1.341.423-2.03.849-2.457.425-.426 1.11-.624 2.445-.849a.485.485 0 0 0 .438-.48.48.48 0 0 0-.44-.48c-1.332-.227-2.018-.425-2.443-.851-.426-.427-.624-1.115-.849-2.455a.48.48 0 0 0-.48-.428.49.49 0 0 0-.481.426c-.226 1.341-.423 2.03-.85 2.457-.424.426-1.108.624-2.44.85a.48.48 0 0 0-.442.481c0 .26.199.448.439.48 1.335.225 2.02.418 2.444.842.426.425.623 1.114.849 2.466.04.24.23.423.482.423"
                                                                                                            clip-rule="evenodd">
                                                                                                        </path>
                                                                                                    </svg></span>
                                                                                                <div
                                                                                                    class="flex items-center justify-between w-full">
                                                                                                    <div class="section-item-title-AQqE5v title-bt78aP"
                                                                                                        title="AI 编程">AI
                                                                                                        编程</div>
                                                                                                </div>
                                                                                            </a></span></div>
                                                                                </div>
                                                                                <div role="button" tabindex="0"
                                                                                    aria-disabled="true"
                                                                                    aria-roledescription="draggable"
                                                                                    aria-describedby="DndDescribedBy-0"
                                                                                    class="relative">
                                                                                    <div class="section-YNwCJ1"
                                                                                        data-testid="skill-page-item-3"
                                                                                        position="3"><span><a
                                                                                                draggable="false"
                                                                                                class="section-item-a3Yv28 nav-link-niM1IA"
                                                                                                href="/chat/create-image"><span
                                                                                                    role="img"
                                                                                                    class="semi-icon semi-icon-default text-16 p-2"><svg
                                                                                                        xmlns="http://www.w3.org/2000/svg"
                                                                                                        width="1em"
                                                                                                        height="1em"
                                                                                                        fill="none"
                                                                                                        viewBox="0 0 24 24">
                                                                                                        <path
                                                                                                            fill="currentColor"
                                                                                                            fill-rule="evenodd"
                                                                                                            d="M19.11 9.827c.26 0 .451-.192.488-.445.23-1.406.43-2.127.865-2.575.433-.447 1.131-.654 2.49-.89a.503.503 0 0 0 .446-.502.5.5 0 0 0-.447-.503c-1.358-.237-2.056-.445-2.49-.892-.433-.447-.634-1.168-.864-2.571-.037-.256-.227-.449-.488-.449-.257 0-.45.193-.49.447-.23 1.405-.432 2.126-.865 2.573s-1.13.655-2.486.892a.5.5 0 0 0-.451.503c0 .273.203.47.447.503 1.36.235 2.057.438 2.49.882.433.445.635 1.167.864 2.583.04.252.235.444.491.444M3.853 3.207h9.058v1.961H3.853v9.867l1.488-1.327a2.8 2.8 0 0 1 3.704-.037l1.011.867 3.428-2.886a2.8 2.8 0 0 1 3.621-.001l2.957 2.483v-2.346h1.907v7.601c0 1.084-.854 1.962-1.907 1.962H3.852c-1.052 0-1.906-.878-1.906-1.962V5.17c0-1.084.854-1.962 1.907-1.962m16.209 13.46-4.163-3.497a.93.93 0 0 0-1.207 0l-4.038 3.399a.93.93 0 0 1-1.214-.006l-1.615-1.385a.933.933 0 0 0-1.235.012l-2.737 2.44v1.76h16.209zm-9.535-7.625c0 1.084-.854 1.962-1.907 1.962s-1.907-.878-1.907-1.962c0-1.083.854-1.961 1.907-1.961s1.907.878 1.907 1.961"
                                                                                                            clip-rule="evenodd">
                                                                                                        </path>
                                                                                                    </svg></span>
                                                                                                <div
                                                                                                    class="flex items-center justify-between w-full">
                                                                                                    <div class="section-item-title-AQqE5v title-bt78aP"
                                                                                                        title="图像生成">
                                                                                                        图像生成</div>
                                                                                                </div>
                                                                                            </a></span></div>
                                                                                </div>
                                                                                <div role="button" tabindex="0"
                                                                                    aria-disabled="true"
                                                                                    aria-roledescription="draggable"
                                                                                    aria-describedby="DndDescribedBy-0"
                                                                                    class="relative"></div>
                                                                                <div role="button" tabindex="0"
                                                                                    aria-disabled="true"
                                                                                    aria-roledescription="draggable"
                                                                                    aria-describedby="DndDescribedBy-0"
                                                                                    class="relative">
                                                                                    <div class="section-YNwCJ1"
                                                                                        data-testid="skill-page-item-more"
                                                                                        data-expand="false" tabindex="0"
                                                                                        aria-describedby="jbbqdyv"
                                                                                        data-popupid="jbbqdyv">
                                                                                        <div
                                                                                            class="section-item-a3Yv28 nav-link-niM1IA cursor-pointer">
                                                                                            <span role="img"
                                                                                                class="semi-icon semi-icon-default text-16 p-2"><svg
                                                                                                    xmlns="http://www.w3.org/2000/svg"
                                                                                                    width="1em"
                                                                                                    height="1em"
                                                                                                    fill="none"
                                                                                                    viewBox="0 0 24 24">
                                                                                                    <path
                                                                                                        fill="currentColor"
                                                                                                        fill-rule="evenodd"
                                                                                                        d="M17.377 11.625a.57.57 0 0 0 .569-.504c.267-1.592.502-2.41 1.007-2.917s1.319-.74 2.902-1.007a.576.576 0 0 0 .52-.57.57.57 0 0 0-.522-.57c-1.582-.269-2.395-.504-2.9-1.01-.505-.507-.74-1.324-1.007-2.914-.043-.289-.265-.508-.57-.508-.299 0-.524.219-.571.506-.268 1.592-.502 2.409-1.008 2.916-.504.506-1.316.741-2.897 1.01a.57.57 0 0 0-.525.57c0 .31.236.532.521.57 1.585.266 2.397.495 2.902 1 .505.503.74 1.32 1.007 2.926a.58.58 0 0 0 .572.502M4.25 2.125c-1.1 0-2 .9-2 2V9c0 1.1.9 2 2 2H9c1.1 0 2-.9 2-2V4.125c0-1.1-.9-2-2-2zm0 2H9V9H4.25zM13 15c0-1.1.9-2 2-2h4.75c1.1 0 2 .9 2 2v4.75c0 .85-.9 1.75-2 2H15c-1.1-.25-2-.9-2-2zm6.75 0H15v4.75h4.75zm-15.5-2c-1.1 0-2 .9-2 2v4.75c0 1.1.9 2 2 2H9c1.1 0 2-.9 2-2V15c0-1.1-.9-2-2-2zm0 2H9v4.75H4.25z"
                                                                                                        clip-rule="evenodd">
                                                                                                    </path>
                                                                                                </svg></span>
                                                                                            <div
                                                                                                class="flex items-center justify-between w-full">
                                                                                                <div class="section-item-title-AQqE5v title-bt78aP"
                                                                                                    title="更多">更多<div
                                                                                                        class="flex-1 justify-end flex items-center">
                                                                                                        <span role="img"
                                                                                                            class="semi-icon semi-icon-default text-14 text-s-color-text-quaternary p-3"><svg
                                                                                                                xmlns="http://www.w3.org/2000/svg"
                                                                                                                width="1em"
                                                                                                                height="1em"
                                                                                                                fill="none"
                                                                                                                viewBox="0 0 24 24">
                                                                                                                <path
                                                                                                                    fill="currentColor"
                                                                                                                    d="M7.707 21.707a1 1 0 0 1 0-1.414L16 12 7.707 3.707a1 1 0 0 1 1.414-1.414l8.293 8.293a2 2 0 0 1 0 2.828l-8.293 8.293a1 1 0 0 1-1.414 0">
                                                                                                                </path>
                                                                                                            </svg></span>
                                                                                                    </div>
                                                                                                </div>
                                                                                            </div>
                                                                                        </div>
                                                                                    </div>
                                                                                </div>
                                                                                <div id="DndDescribedBy-0"
                                                                                    style="display: none;">
                                                                                    To pick up a draggable item, press
                                                                                    the space bar.
                                                                                    While dragging, use the arrow keys
                                                                                    to move the item.
                                                                                    Press space again to drop the item
                                                                                    in its new position, or press escape
                                                                                    to cancel.
                                                                                </div>
                                                                                <div id="DndLiveRegion-0"
                                                                                    style="position: fixed; top: 0px; left: 0px; width: 1px; height: 1px; margin: -1px; border: 0px; padding: 0px; overflow: hidden; clip: rect(0px, 0px, 0px, 0px); clip-path: inset(100%); white-space: nowrap;"
                                                                                    role="status" aria-live="assertive"
                                                                                    aria-atomic="true"></div>
                                                                            </div>
                                                                            <div
                                                                                class="w-full h-[0.5px] bg-s-color-border-secondary px-4 mb-8">
                                                                            </div>
                                                                            <div class="section-YNwCJ1">
                                                                                <div style="height: inherit;">
                                                                                    <div class="sticky-el-ikzmqM">
                                                                                        <div>
                                                                                            <div data-testid="sidebar-section-item"
                                                                                                class="section-item-a3Yv28 mainItem-tnEtj8">
                                                                                                <span role="img"
                                                                                                    class="semi-icon semi-icon-default text-16 p-2 mr-8"><svg
                                                                                                        xmlns="http://www.w3.org/2000/svg"
                                                                                                        width="1em"
                                                                                                        height="1em"
                                                                                                        fill="none"
                                                                                                        viewBox="0 0 24 24">
                                                                                                        <path
                                                                                                            fill="currentColor"
                                                                                                            fill-rule="evenodd"
                                                                                                            d="M13.5 17a2 2 0 0 0-1.082.318L8.5 19.837V17h-5V4h17v13zm7 2h-7l-5.46 3.51a1 1 0 0 1-1.54-.842V19h-3a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h17a2 2 0 0 1 2 2v13a2 2 0 0 1-2 2M7.3 11.8a1.3 1.3 0 1 0 0-2.6 1.3 1.3 0 0 0 0 2.6m6-1.3a1.3 1.3 0 1 1-2.6 0 1.3 1.3 0 0 1 2.6 0m3.4 1.3a1.3 1.3 0 1 0 0-2.6 1.3 1.3 0 0 0 0 2.6"
                                                                                                            clip-rule="evenodd">
                                                                                                        </path>
                                                                                                    </svg></span>
                                                                                                <div
                                                                                                    class="section-item-title-AQqE5v title-yu3XdW">
                                                                                                    最近对话</div>
                                                                                                <div
                                                                                                    class="collapse-icon-wrapper-_p9iJG">
                                                                                                    <span role="img"
                                                                                                        class="semi-icon semi-icon-default right-icon-TwtNgv"
                                                                                                        data-testid="thread_list_collapse_close_icon"><svg
                                                                                                            xmlns="http://www.w3.org/2000/svg"
                                                                                                            width="1em"
                                                                                                            height="1em"
                                                                                                            fill="none"
                                                                                                            viewBox="0 0 24 24">
                                                                                                            <path
                                                                                                                fill="currentColor"
                                                                                                                d="M21.707 7.293a1 1 0 0 0-1.414 0L12 15.586 3.707 7.293a1 1 0 0 0-1.414 1.414L10.586 17a2 2 0 0 0 2.828 0l8.293-8.293a1 1 0 0 0 0-1.414">
                                                                                                            </path>
                                                                                                        </svg></span>
                                                                                                </div>
                                                                                            </div>
                                                                                        </div>
                                                                                    </div>
                                                                                </div>
                                                                                <div class="collapse-content-w3YzO3 collapse-open-_i5_BE"
                                                                                    style="height: 42px;">
                                                                                    <div class="flex flex-col gap-2">
                                                                                        <div
                                                                                            class="shrink min-h-0 flex flex-col">
                                                                                            <div class="section-YNwCJ1">
                                                                                                <div
                                                                                                    class="pl-16 pb-10 text-14 chat-thread-list-section">
                                                                                                    <div class="relative pl-10 pt-1"
                                                                                                        style="height: 32px; --thread-item-height: 32px;">
                                                                                                        <div
                                                                                                            class="thread-item-transition-tk7Tx0 flex flex-col gap-2">
                                                                                                            <div
                                                                                                                class="thread-item-transition-enter-done thread-item-transition-exit-done">
                                                                                                                <span><a id="conversation_15911435049397762"
                                                                                                                        draggable="false"
                                                                                                                        data-testid="chat_list_thread_item"
                                                                                                                        aria-current="page"
                                                                                                                        class="section-item-a3Yv28 chat-item-XHPPHk active-link-KlbNDV active-KHfO8U e2e-test-active !h-32 no-select"
                                                                                                                        href="/chat/15911435049397762">
                                                                                                                        <div
                                                                                                                            class="wrapper-VfRFsF !h-32">
                                                                                                                            <div
                                                                                                                                class="content-fPccND">
                                                                                                                                <span
                                                                                                                                    data-testid="chat_list_item_title"
                                                                                                                                    class="title-U4bT3h">分析爆款视频</span>
                                                                                                                            </div>
                                                                                                                        </div>
                                                                                                                        <div class="extra-tWqa8b flex items-center justify-end gap-6"
                                                                                                                            data-testid="chat_list_item_setting_more_15911435049397762">
                                                                                                                            <div
                                                                                                                                class="chat-item-menu-wrapper-UU1OKN">
                                                                                                                            </div>
                                                                                                                            <div
                                                                                                                                class="p-1 feed-list-item-tool-button-hide-on-active">
                                                                                                                            </div>
                                                                                                                        </div>
                                                                                                                        <div class="chat-item-overflow-tooltip-trigger-zZpes1"
                                                                                                                            tabindex="0"
                                                                                                                            aria-describedby="elmgy77"
                                                                                                                            data-popupid="elmgy77">
                                                                                                                        </div>
                                                                                                                    </a></span>
                                                                                                            </div>
                                                                                                        </div>
                                                                                                    </div>
                                                                                                </div>
                                                                                            </div>
                                                                                        </div>
                                                                                    </div>
                                                                                </div>
                                                                                <div
                                                                                    class="placeholder-CNAjXZ collapse-open-_i5_BE">
                                                                                </div>
                                                                            </div>
                                                                        </div>
                                                                    </div>
                                                                </div>
                                                            </div>
                                                        </div>
                                                    </div>
                                                </div>
                                            </div>
                                            <div
                                                class="mx-8 p-4 pb-0 border-0 border-t-1 border-solid border-s-color-border-tertiary">
                                                <div class="flex py-4">
                                                    <div data-testid="sidebar-section-item"
                                                        class="section-item-a3Yv28 flex-1 !p-0">
                                                        <div data-testid="not_login_about_us" class="button-WYHAlH"
                                                            aria-expanded="false" aria-haspopup="dialog" tabindex="0"
                                                            aria-controls="51mxmzh" data-popupid="51mxmzh"><span
                                                                role="img"
                                                                class="semi-icon semi-icon-default text-s-color-text-tertiary text-16 p-2"><svg
                                                                    xmlns="http://www.w3.org/2000/svg" width="1em"
                                                                    height="1em" fill="none" viewBox="0 0 24 24">
                                                                    <path fill="currentColor"
                                                                        d="M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18m0 2C5.925 23 1 18.075 1 12S5.925 1 12 1s11 4.925 11 11-4.925 11-11 11m-1-7.5v-4a1 1 0 1 1 0-2h1.004c.55 0 .998.446.999.996.002 1.668-.003 3.336-.003 5.004h.5a1 1 0 1 1 0 2h-3a1 1 0 1 1 0-2zm1-7a1 1 0 1 1 0-2 1 1 0 0 1 0 2">
                                                                    </path>
                                                                </svg></span><span
                                                                class="button-text-Dtnf4V">关于豆包</span></div>
                                                    </div>
                                                    <div class="flex gap-2 ml-8">
                                                        <div><button tabindex="0"
                                                                class="semi-button semi-button-primary semi-button-light container-G2_qkq size-default-al8bvc theme-borderless-GZK9FJ !w-40 !h-40 icon-fORBHr hoverable-z11eml set-svg-full-GYIMUI semi-button-with-icon semi-button-with-icon-only"
                                                                type="button" aria-disabled="false"
                                                                aria-describedby="vpa265b" data-popupid="vpa265b"><span
                                                                    class="semi-button-content"><span role="img"
                                                                        class="semi-icon semi-icon-default !text-18"><svg
                                                                            xmlns="http://www.w3.org/2000/svg"
                                                                            width="1em" height="1em" fill="none"
                                                                            viewBox="0 0 24 24">
                                                                            <path fill="currentColor"
                                                                                fill-rule="evenodd"
                                                                                d="M15.707 11.707a1 1 0 0 0-1.414-1.414L13 11.586V3.5a1 1 0 1 0-2 0v8.086l-1.293-1.293a1 1 0 1 0-1.414 1.414l3 3a1 1 0 0 0 1.414 0zM4.5 5a2 2 0 0 0-2 2v11H1a1 1 0 1 0 0 2h22a1 1 0 1 0 0-2h-1.5V7a2 2 0 0 0-2-2H16v2h3.5v11h-15V7H8V5z"
                                                                                clip-rule="evenodd"></path>
                                                                        </svg></span></span></button></div>
                                                    </div>
                                                </div>
                                            </div>
                                        </div>
                                    </aside>
                                </nav>
                                <main data-container-name="main"
                                    class="flex-1 min-w-0 flex items-stretch relative main-container-XWG2HU center-bg-PFaXD4">
                                    <div data-testid="immersive_side_bar_chat"
                                        class="flex relative w-full h-full overflow-hidden justify-center"
                                        sidebar-visible="false" dir="ltr">
                                        <div class="container-pQp8GY flex-1 min-w-0">
                                            <div class="header-bZwrab">
                                                <div class="relative">
                                                    <div
                                                        class="container-W2g3Q4 absolute z-10 pointer-events-none simple-header-GjW5hT">
                                                        <div class="inner-ziqSCo">
                                                            <div class="left-aEZQaL flex-1 !min-w-0 overflow-hidden">
                                                                <div class="semi-space pl-20 pointer-events-auto w-full empty:hidden semi-space-align-center semi-space-horizontal"
                                                                    style="gap: 12px;" x-semi-prop="children"><button
                                                                        data-testid="siderbar_closed_status_btn"
                                                                        class="semi-button semi-button-primary semi-button-borderless w-28 h-28 p-0 rounded-s-radius-xs semi-button-with-icon semi-button-with-icon-only"
                                                                        type="button" aria-disabled="false"><span
                                                                            class="semi-button-content"><span role="img"
                                                                                class="semi-icon semi-icon-default text-20 text-s-color-text-secondary"><svg
                                                                                    xmlns="http://www.w3.org/2000/svg"
                                                                                    width="1em" height="1em" fill="none"
                                                                                    viewBox="0 0 24 24">
                                                                                    <path fill="currentColor"
                                                                                        fill-rule="evenodd"
                                                                                        d="M21 5H11v14h10zM3 5h6v14H3zm0-2a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h18a2 2 0 0 0 2-2V5a2 2 0 0 0-2-2zm2 4.25a.75.75 0 0 0 0 1.5h2a.75.75 0 0 0 0-1.5zm-.75 3.5A.75.75 0 0 1 5 10h2a.75.75 0 0 1 0 1.5H5a.75.75 0 0 1-.75-.75m.75 2a.75.75 0 0 0 0 1.5h2a.75.75 0 0 0 0-1.5z"
                                                                                        clip-rule="evenodd"></path>
                                                                                </svg></span></span></button><button
                                                                        class="py-6 pl-8 pr-10 rounded-16 flex items-center bg-s-color-bg-body text-s-color-brand-primary-default whitespace-nowrap cursor-pointer hover:text-s-color-text-invert-intact-primary create-chat-eoxiW5"><span
                                                                            role="img"
                                                                            class="semi-icon semi-icon-default text-12 p-2 mr-4"><svg
                                                                                xmlns="http://www.w3.org/2000/svg"
                                                                                width="1em" height="1em" fill="none"
                                                                                viewBox="0 0 24 24">
                                                                                <path fill="currentColor"
                                                                                    d="M12 2a1 1 0 0 0-1 1v8H3a1 1 0 1 0 0 2h8v8a1 1 0 1 0 2 0v-8h8a1 1 0 1 0 0-2h-8V3a1 1 0 0 0-1-1">
                                                                                </path>
                                                                            </svg></span>
                                                                        <p class="s-font-xs-strong">新对话</p>
                                                                    </button>
                                                                    <div
                                                                        style="width: 1px; height: 30px; background-color: var(--s-color-border-secondary, rgba(0, 0, 0, 0.12));">
                                                                    </div>
                                                                    <div>
                                                                        <div
                                                                            class="w-full h-full flex flex-col jusitfy-center">
                                                                            <div
                                                                                class="-ml-4 text-s-color-text-primary s-font-small-strong box-border">
                                                                                <div
                                                                                    class="px-4 w-fit max-w-full flex items-center justify-start rounded-s-radius-xxs hover:bg-s-color-bg-trans cursor-pointer select-none hover:u-hover-show-parent-CigIit">
                                                                                    <div class="truncate">分析爆款视频</div>
                                                                                    <span role="img"
                                                                                        class="semi-icon semi-icon-default block !text-14 p-2 ml-2 flex-shrink-0 text-s-color-text-quaternary u-hover-show-child-PJaPFm"><svg
                                                                                            xmlns="http://www.w3.org/2000/svg"
                                                                                            width="1em" height="1em"
                                                                                            fill="none"
                                                                                            viewBox="0 0 24 24">
                                                                                            <path fill="currentColor"
                                                                                                fill-rule="evenodd"
                                                                                                d="m18.151 3.814-.715.716 1.134 1.134.715-.716zm-8.046 8.047 6.27-6.27 1.134 1.134-6.27 6.27-1.4.266zm-.667 3.512 2.174-.414a2 2 0 0 0 1.041-.55l8.754-8.754a1 1 0 0 0 0-1.414l-2.549-2.548a1 1 0 0 0-1.414 0l-8.753 8.753a2 2 0 0 0-.55 1.041l-.414 2.175-.027.144-.237 1.246a.5.5 0 0 0 .584.585l1.246-.237.144-.027M7.444 3.253c2.223-.846 4.838-.778 7.16.301l-1.535 1.534c-1.646-.574-3.407-.54-4.915.034-2.474.94-4.336 3.362-3.744 7.212.446 2.895 2.184 4.882 4.184 6.19 2.023 1.322 4.231 1.891 5.39 1.964a1 1 0 1 1-.124 1.996c-1.508-.094-4.05-.776-6.36-2.286-2.333-1.526-4.512-3.955-5.066-7.56-.736-4.78 1.652-8.11 5.01-9.386m6.854 15.725c-2.242-.28-4.011-1.304-5.21-2.317l2.802-.51a7.8 7.8 0 0 0 2.62.838c1.859.088 3.008-.236 3.703-.688.67-.436 1.024-1.059 1.162-1.839.233-1.323-.185-2.996-.809-4.433l1.488-1.537c.865 1.726 1.668 4.178 1.29 6.317-.216 1.229-.83 2.38-2.04 3.168-1.181.768-2.813 1.114-4.932 1.008l-.037-.002z"
                                                                                                clip-rule="evenodd">
                                                                                            </path>
                                                                                        </svg></span>
                                                                                    <div class="flex-1"></div>
                                                                                </div>
                                                                            </div>
                                                                            <div
                                                                                class="w-full flex s-font-xxs items-center text-s-color-text-tertiary truncate">
                                                                                内容由 AI 生成</div>
                                                                        </div>
                                                                    </div>
                                                                    <div class="flex-1 min-w-0"></div>
                                                                </div>
                                                            </div>
                                                            <div class="right-Qq5rMz">
                                                                <div class="semi-space pr-16 pointer-events-auto semi-space-align-center semi-space-horizontal semi-space-tight-horizontal semi-space-tight-vertical"
                                                                    x-semi-prop="children"><button
                                                                        data-testid="thread_share_btn_right_side"
                                                                        aria-describedby="5rrj537" tabindex="0"
                                                                        data-popupid="5rrj537"
                                                                        class="semi-button semi-button-primary semi-button-size-small semi-button-light container-G2_qkq size-small-XcNWdw theme-borderless-GZK9FJ !w-40 !h-40 !rounded-4 after:bg-black share-btn-K3IhBo botButton-sctORC hoverable-z11eml set-svg-full-GYIMUI semi-button-with-icon semi-button-with-icon-only"
                                                                        type="button" aria-disabled="false"><span
                                                                            class="semi-button-content"><span role="img"
                                                                                class="semi-icon semi-icon-default"><svg
                                                                                    xmlns="http://www.w3.org/2000/svg"
                                                                                    width="1em" height="1em" fill="none"
                                                                                    viewBox="0 0 24 24">
                                                                                    <path fill="currentColor"
                                                                                        fill-rule="evenodd"
                                                                                        d="M12.719 13.833v3.64l7.641-5.872.264-.203-.264-.203-7.641-5.884v3.185l-1.688.302c-4.095.732-6.716 3.722-7.625 7.786q.668-.605 1.457-1.078c1.647-.983 3.551-1.433 5.693-1.553zM10.67 6.781c-6.405 1.144-9.6 6.714-9.669 12.991a19 19 0 0 0 .006.713c.012.458.018.686.062.806a.767.767 0 0 0 1.248.29c.093-.087.23-.346.502-.865a12 12 0 0 1 .232-.422c1.307-2.267 3.043-3.526 5.571-4.043.632-.13 1.312-.213 2.048-.254v2.512c0 .89 0 1.335.155 1.583.206.331.582.517.97.478.291-.029.643-.3 1.348-.84l8.465-6.506c.717-.55 1.075-.826 1.234-1.147.21-.428.21-.93 0-1.357-.157-.321-.516-.597-1.232-1.148l-8.466-6.52c-.705-.542-1.057-.813-1.348-.842a1.02 1.02 0 0 0-.971.478c-.155.248-.155.692-.155 1.58z"
                                                                                        clip-rule="evenodd"></path>
                                                                                </svg></span></span></button>
                                                                    <div>
                                                                        <div class="container-UQdht2"
                                                                            style="--var-arrow-right: 47px;"
                                                                            data-testid="chat_header_download_client">
                                                                            <div class="relative" aria-expanded="false"
                                                                                aria-haspopup="dialog" tabindex="0"
                                                                                aria-controls="kmuchiz"
                                                                                data-popupid="kmuchiz"><button
                                                                                    class="semi-button semi-button-primary samantha-button-Gqjh9l tertiary-a_ZJsN medium-MN8t8q icon-kJ70hQ !pr-14 !rounded-12 border-0 flex items-center justify-center text-s-font-base-strong btn-WcWsSK semi-button-with-icon"
                                                                                    type="button"
                                                                                    aria-disabled="false"><span
                                                                                        class="semi-button-content"><span
                                                                                            role="img"
                                                                                            class="semi-icon semi-icon-default icon-white-c3EP_w text-20 mac-icon"><svg
                                                                                                xmlns="http://www.w3.org/2000/svg"
                                                                                                width="1em" height="1em"
                                                                                                fill="none"
                                                                                                viewBox="0 0 16 16">
                                                                                                <path
                                                                                                    fill="currentColor"
                                                                                                    d="M10.845 3.623q.159 0 .493.038.34.03.773.167.432.135.88.44.447.302.826.848a8 8 0 0 0-.288.205 4 4 0 0 0-.554.53 3.2 3.2 0 0 0-.545.872q-.228.524-.228 1.25 0 .835.288 1.41a3.3 3.3 0 0 0 .682.933q.394.356.698.523.31.16.333.167-.008.03-.114.34-.105.304-.333.789a7 7 0 0 1-.576 1 15 15 0 0 1-.675.887 3.2 3.2 0 0 1-.75.69 1.6 1.6 0 0 1-.91.273 2.1 2.1 0 0 1-.659-.091 4 4 0 0 1-.523-.212 4 4 0 0 0-.538-.205 2.5 2.5 0 0 0-.735-.09q-.576 0-.963.15-.38.16-.72.311a2 2 0 0 1-.804.152q-.705 0-1.243-.56a13 13 0 0 1-1.091-1.342 8.5 8.5 0 0 1-.788-1.433 10 10 0 0 1-.569-1.72A8 8 0 0 1 2 8.124q0-1.455.553-2.448.555-.993 1.418-1.5a3.5 3.5 0 0 1 1.796-.508q.493 0 .925.159.44.158.818.326a1.8 1.8 0 0 0 .69.159q.296 0 .697-.167.402-.174.887-.349a3.2 3.2 0 0 1 1.061-.174m-.53-1.228a3.1 3.1 0 0 1-.955.766q-.57.303-1.077.303a1 1 0 0 1-.204-.023l-.023-.106a2 2 0 0 1-.007-.167q0-.576.25-1.122.249-.545.576-.91A3.3 3.3 0 0 1 9.89.342Q10.512.023 11.08 0q.023.129.023.296 0 .584-.22 1.137a3.6 3.6 0 0 1-.568.962">
                                                                                                </path>
                                                                                            </svg></span><span
                                                                                            class="semi-button-content-right"
                                                                                            x-semi-prop="children">下载电脑版</span></span></button>
                                                                            </div>
                                                                        </div>
                                                                    </div><button data-testid="to_login_button"
                                                                        class="semi-button semi-button-primary samantha-button-Gqjh9l secondary-ra2OFJ medium-MN8t8q login-btn-header-A2xiZs"
                                                                        type="button" aria-disabled="false"><span
                                                                            class="semi-button-content"
                                                                            x-semi-prop="children">登录</span></button>
                                                                </div>
                                                            </div>
                                                        </div>
                                                    </div>
                                                </div>
                                            </div>
                                            <div class="inter-rWzItm">
                                                <div data-table-spillover="true"
                                                    class="message-list-V8qfyv table-spillover-FGChQM slide-up-DojkpW opacity-0 transition-opacity duration-400 opacity-100">
                                                    <div data-testid="scroll_view"
                                                        class="scroll-view-XcV8YY container-kbJd0r reverse-l21piI">
                                                        <div class="content-t1_P48">
                                                            <div class="scrollable-LNO7hx reverse-R2hqfx show-scrollbar-ghFI1k"
                                                                data-testid="message-list">
                                                                <div class="bottom-CNMEPb">
                                                                    <div class="container-arOxqB chrome70-container"
                                                                        style="--right-side-width: 0px; --left-side-width: 0px; --center-content-max-width: 848px;">
                                                                        <div class="inner-FyM8gE bottom-item-zygHJp">
                                                                            <div class="bottom-placeholder-yk2HVu">
                                                                            </div>
                                                                        </div>
                                                                    </div>
                                                                    <div class="container-gTazL1"
                                                                        style="height: min(100%, 50px);"></div>
                                                                </div>
                                                                <div class="inter-jQQQ8P">
                                                                    <div class="container-PrUkKo">
                                                                        <div class="item-hGGxLi">
                                                                            <div class="container-arOxqB chrome70-container"
                                                                                style="--right-side-width: 0px; --left-side-width: 0px; --center-content-max-width: 848px;">
                                                                                <div class="inner-FyM8gE inner-item-swzCut"
                                                                                    data-target-id="message-box-target-id"
                                                                                    data-testid="union_message">
                                                                                    <div data-testid="message-block-container"
                                                                                        class="message-block-container-aFugD6"
                                                                                        style="--message-block-container-inline-width: 793.0333251953125px;">
                                                                                        <div data-testid="send_message"
                                                                                            class="flex flex-row w-full justify-end w-full max-w-full s-font-base text-s-color-text-secondary p-0 rounded-s-radius-s bg-transparent data-[attr=select-mode]:-mt-10 data-[attr=select-mode]:py-10 data-[attr=select-mode]:px-16 data-[attr=select-mode]:sm:p-10 data-[attr=select-mode]:hover:bg-s-color-bg-base data-[attr=select-mode]:hover:rounded-s-radius-xs data-[attr=select-mode]:has-[:checked]:bg-s-color-bg-trans data-[attr=select-mode]:has-[:checked]:rounded-s-radius-xs data-[attr=select-mode]:pointer-events-none">
                                                                                            <div
                                                                                                class="flex flex-col flex-grow max-w-full min-w-0">
                                                                                                <div data-testid="message_content"
                                                                                                    data-plugin-identifier="Symbol(infra:send-message-box:text)"
                                                                                                    class="flex flex-row w-full justify-end"
                                                                                                    data-message-id="15877655854852098">
                                                                                                    <div data-testid="message_text_content"
                                                                                                        class="container-ZzKwSY bg-s-color-bg-trans rounded-s-radius-s text-s-color-text-secondary s-font-base sm:text-15 max-w-450 px-16 py-9 w-fit min-w-0 !text-[length:var(--message-send-text-content-font-size,16px)]">
                                                                                                        <a class="link-ZNPgAX link-D9Wif2"
                                                                                                            href="https://www.douyin.com/video/7514323799211756863"
                                                                                                            target="_blank">https://www.douyin.com/video/7514323799211756863</a>提取文案，给出爆款原因分析。以JSON格式返回{“文案”：“xxxx”,“爆款原因分析”:“XXX”}
                                                                                                    </div>
                                                                                                </div>
                                                                                                <div class="answer-action-bar-pgm2JD hide-nrkYp3 answer-action-bar flex flex-col justify-end"
                                                                                                    data-testid="message_action_bar">
                                                                                                </div>
                                                                                            </div>
                                                                                        </div>
                                                                                    </div>
                                                                                </div>
                                                                            </div>
                                                                        </div>
                                                                    </div>
                                                                    <div class="container-PrUkKo">
                                                                        <div class="item-hGGxLi">
                                                                            <div class="container-arOxqB chrome70-container"
                                                                                style="--right-side-width: 0px; --left-side-width: 0px; --center-content-max-width: 848px;">
                                                                                <div class="inner-FyM8gE inner-item-swzCut"
                                                                                    data-target-id="message-box-target-id"
                                                                                    data-testid="union_message">
                                                                                    <div data-testid="message-block-container"
                                                                                        class="message-block-container-aFugD6"
                                                                                        style="--message-block-container-inline-width: 793.0333251953125px;">
                                                                                        <div data-testid="receive_message"
                                                                                            class="flex flex-row w-full w-full max-w-full s-font-base text-s-color-text-secondary p-0 rounded-s-radius-s bg-transparent group data-[attr=select-mode]:-mt-10 data-[attr=select-mode]:py-10 data-[attr=select-mode]:px-16 data-[attr=select-mode]:sm:p-10 data-[attr=select-mode]:hover:bg-s-color-bg-base data-[attr=select-mode]:hover:rounded-s-radius-xs data-[attr=select-mode]:has-[:checked]:bg-s-color-bg-trans data-[attr=select-mode]:has-[:checked]:rounded-s-radius-xs data-[attr=select-mode]:pointer-events-none">
                                                                                            <div
                                                                                                class="flex flex-col flex-grow max-w-full min-w-0">
                                                                                                <div data-testid="message_content"
                                                                                                    data-message-id="15877655854852610"
                                                                                                    class="flex flex-row w-full">
                                                                                                    <div data-plugin-identifier="Symbol(infra:receive-message-box:text)"
                                                                                                        class="w-full">
                                                                                                        <div data-testid="message_text_content"
                                                                                                            theme-mode="light"
                                                                                                            class="container-ZYIsnH flow-markdown-body theme-samantha-Nbr9UN"
                                                                                                            dir="ltr"
                                                                                                            data-show-indicator="false">
                                                                                                            <div
                                                                                                                class="auto-hide-last-sibling-br paragraph-JOTKXA paragraph-element br-paragraph-space">
                                                                                                                {"文案":"用一顿饭换第一桶金。就这么一个特别简单的动作就能赚到钱，我告诉你该怎么做。这是一个真实的案例，上周末的时候内部视频会议，很多老伙计都知道，有个老伙计分享了一个她赚点小钱的案例。她自己也没想到，在国外的网站上看到了一个叫白噪音，觉得这个特别好，就在国内的网站上搜，找半天找不着，好不容易找着了。找着了以后突然想，别人是不是也会遇到？她就把自己在网上搜到一些没有版权的白噪音打包了，打包了以后随手挂到某宝上了，结果也没做推广，用户就来了越来越多。后来她甚至把这个做成一个课程，为什么要做这样的案例？因为这种案例是真实的，是贴近老百姓的，而且基本上就能做。把一个什么东西觉得对别人有用，直接放在网站上就卖出去了。这是一套非常有效的方法和习惯。我告诉大家每个步骤该怎么做，其实里面是有方法论的。而且很多人之所以没有做成，是因为一个是不知道该怎么做，另外一个就是受限了。所以我跟大家分享一下，拿这么一张白纸，折成两半以后，在其中的一半就想，你想到什么写什么，遇到的不爽的事情、不开心的事情，什么事一直做一直没有成果，想要什么东西，但是没有的。我给大家举个例子，比如我就随便举个例子，拿今天来说，昨晚没睡好，一条，第二条，早晨没精神，浑身冒汗，一直想减肥，减不下去，最近没有灵感，陷入一个瓶颈里面出不来，做事的时候经常被打断。姑娘，做事不太专注，想到什么就写什么，就写出十条来。很多人说我写不出十条来，那就写二十条，写不出
                                                                                                                20
                                                                                                                条怎么办？写出
                                                                                                                100
                                                                                                                条。什么意思？很多人做这个事情老想的是一次就把它做好，就写这个东西，这个不好，这个不好，这个好，不要批判，想到什么就写什么，这个就好。就好像很多人打枪瞄瞄半天，一枪就没打中，还是拿着枪一顿乱枪，总有一枪有可能就干到你。所以各位记住，想有一个好主意的方法是先拥有
                                                                                                                100
                                                                                                                个糟糕的主意，去把这个主意列出来，先列出来，先不管它，先不批判，如果不行，过了明天再列，后天再列就没事，有空的时候花个三分钟、五分钟就干这个事，能理解我的意思吧？列完了以后看看哪个不合适，把它划掉，哪个是合适的，哪个是合适的，有可能把它留下来。很多时候就是生活中的一个小问题、小挫折，比如像
                                                                                                                Uber，就是因为打不着车，这个人打不着车怎么办？就做了个
                                                                                                                Uber。还有大家知道学聘网，在学校的时候找工作找不着，后来怎么办？搞一个学聘网吧，就像我个人来说，很多老伙计说不知道新闻怎么读，从哪获取信息，怎么拆解，怎么读不知道，所以做了一个姜胡日报，包括遇到很多老伙计的问题，把那些问题整理出来，就写了本书叫价值新法，遇到什么样的问题就想到了，就把它写出来。写完了以后注意，这边左侧就是你的想法，就是遇到的挫折、困难、不爽的地方，就别人遇到的问题，把它写出来，划掉一些觉得没意思的，在这边右边这个部分注意，不是想好解决方案才去做。很多人都有一个缺陷，要想好一个完整的解决方案才去做，想着想着就进入陷阱了。最好的方法不是想到一个很好的解决方案，而是想到第一步该怎么做，先把第一步做了再说。举个例子，比如说
                                                                                                                Airbnb，看到这个酒店没有人，就很多人没酒店住了怎么办？那我要的第一步是怎么做？不去想做什么，我做个宏伟的网站招聘，我租个办公室，不是就是把自己家那个床拍一张照片，配个文字，告诉你我们家床外出租，我还还有个早饭，放在网站上了，就这么一个简单动作对吧？那你做完了以后，结果没想到
                                                                                                                Airbnb
                                                                                                                它就火了。我自己特别喜欢的一个案例是什么？就布兰森，大家都知道吗？这哥们去去坐飞机，结果那个飞机晚点了，他就很不爽，他就想我能不能我自己搞个航空公司，但他本身就是一个出版社的，去哪整飞机？没飞机，我能不能租一个飞机？你看他没有想那么多，没有想那么复杂，说好怎么去租飞机？给给波音公司打电话，很多人说，那你啥也不是，你给波音打电话，人拒绝了，对啊就很非常有可能拒绝，但他就打了那个电话，人家就借他了，航空公司就出来了。所以很多时候，你想到了个什么东西，你有一个动作，第一个动作做了，这个事就会有反馈，有了反馈就会有第二个动作，就会有第三个动作。我知道很多人会说什么问题，万一失败了怎么办？就我没有失败的成本，我每次讲这个事情的时候，可能就是个失败的成本，对吧？好，那我告诉你个方法，这是真实发生的事，我自己也经常这么做。我不知道，你平时是不是会和朋友聚餐，或者和朋友有时候出去吃吃饭吃饭，有个朋友来，来了以后你要去招待他，我不知道你一顿饭吃多少，可能是
                                                                                                                500，可能是
                                                                                                                1000，你像我今天正好吃顿饭，1000
                                                                                                                多那好，你把它设一个标准，叫做请客吃饭的标准。平时你可能请朋友喝酒吃饭，多少钱写多少，写上平时多少钱，写多少
                                                                                                                500，还是
                                                                                                                1000，比如我
                                                                                                                1000，我告诉你，设了这个标准以后就很好了。左边这个就是你平时想到的，每天想，没空时，有空的时候想想，蹲卫生间的时候想想，发呆的时候想想，坐到公交车上的时候想一想，然后划掉。右边就是第一步，第一步一出来，只要这个第一步，你一看，它是不是低于你请客吃饭的钱，是不是低于你请客吃饭钱，是低于你请客吃饭钱。相当于我不请客了，我做这个事了，可不可以我去做一个尝试，很多事情的成本是非常低的，没你们想的那么可怕，很多时候就是你想的越多，越可怕，最后你会发现你不做了。比如说像我们那个老伙计，把一个无版权的音乐，打个包放到网站上，挂在那他自己都没想到，也不也不做推流，然后来的人越来越多，越来越多，是不是？很多事情就是只要成本低，你就可以去尝试就好了。这是我说的第二个部分，打破大家的一个认知陷阱。第三件事情我给大家讲，你们要学会给自己挂勋章。很多人有个什么样的勋章，我要把一个事情做成，我做成一个项目，又做成一个什么项目，我告诉你，一个更好的勋章叫失败多少次，我叫他失败
                                                                                                                100，将军就是我要失败
                                                                                                                100
                                                                                                                次。什么意思呢？就是我做个实验，我突然想到，我这个东西能不能挂到网站上，我试试，没成功不要紧，成本很低，最多就是请人吃顿饭的事，这顿饭我不请了，失败一次，接下来我失败了一次，失败两次，失败三次，失败四次，失败五次，失败
                                                                                                                100
                                                                                                                次，这是个荣誉，就失败了
                                                                                                                100
                                                                                                                次，这是个荣誉，你们打过游戏没，失败
                                                                                                                100
                                                                                                                次是个荣誉，你要去集齐这
                                                                                                                100
                                                                                                                个荣誉。这
                                                                                                                100
                                                                                                                个荣誉，其实意味着你的成长，意味着你的经验，意味着你开始不断的，接近问题的问题的本身。我不知道大家有没有玩过投壶游戏，玩过投壶游戏，什么投壶游戏？给你个举个例子，有个壶，这边有个箭，瞄准好给你一把金箭，特别好的箭，然后去瞄给你，给你无限长的时间，24
                                                                                                                小时够不够？48
                                                                                                                小时够不够？开始投，你说他中的可能性大还是不中的可能性大？我跟你讲，如果人一个人只能投一次，他可以瞄准
                                                                                                                24
                                                                                                                个小时，他就站在那个位置，我跟你讲，来
                                                                                                                100
                                                                                                                个人，我赌
                                                                                                                100
                                                                                                                次，他投不进去。","爆款原因分析":"1.
                                                                                                                内容贴近大众需求：聚焦低成本创业，解决普通人想创业却怕投入高、不知从何入手的痛点，容易引发共鸣。2.
                                                                                                                案例真实可复制：列举老伙计卖白噪音、Airbnb、布兰森开航空公司等案例，真实具体且操作门槛低，让观众觉得
                                                                                                                “自己也能做”，增强可行性。3.
                                                                                                                方法论清晰易懂：提出记录日常痛点、列出想法与第一步行动、以请客吃饭钱为试错成本等具体方法，步骤明确，观众能快速理解并应用。4.
                                                                                                                语言风格接地气：采用口语化表达，如
                                                                                                                “老伙计”“一顿饭换第一桶金”
                                                                                                                等，拉近与观众距离，亲和力强，易被接受。5.
                                                                                                                激发行动欲：强调
                                                                                                                “先行动再完善”“把失败当荣誉”，打破
                                                                                                                “想太多做太少”
                                                                                                                的思维陷阱，鼓励观众立即尝试，符合大众渴望改变却缺乏行动力的心理，能有效调动积极性。6.
                                                                                                                话题热门：围绕
                                                                                                                “创业”“赚钱”
                                                                                                                等大众关注度高的话题，自带流量属性，容易吸引目标受众。"}
                                                                                                            </div><br
                                                                                                                class="container-utlnW2 wrapper-d0Cc1k undefined">
                                                                                                        </div>
                                                                                                    </div>
                                                                                                </div>
                                                                                                <div class="suggest-message-list-wrapper-Hn7Sfr"
                                                                                                    data-testid="suggest_message_list">
                                                                                                    <div class="suggest-list-item suggest-message-LJeEWd"
                                                                                                        data-testid="suggest_message_item">
                                                                                                        <span
                                                                                                            class="title-nLMW1O suggest-list-item-title"
                                                                                                            dir="ltr">白噪音是什么？有哪些类型？</span><span
                                                                                                            role="img"
                                                                                                            class="semi-icon semi-icon-default icon-gW60yM"><svg
                                                                                                                xmlns="http://www.w3.org/2000/svg"
                                                                                                                width="1em"
                                                                                                                height="1em"
                                                                                                                fill="none"
                                                                                                                viewBox="0 0 24 24">
                                                                                                                <path
                                                                                                                    fill="currentColor"
                                                                                                                    fill-rule="evenodd"
                                                                                                                    d="M12.793 3.793a1 1 0 0 1 1.414 0l7.5 7.5a1 1 0 0 1 0 1.414l-7.5 7.5a1 1 0 0 1-1.414-1.414L18.586 13H3a1 1 0 1 1 0-2h15.586l-5.793-5.793a1 1 0 0 1 0-1.414"
                                                                                                                    clip-rule="evenodd">
                                                                                                                </path>
                                                                                                            </svg></span>
                                                                                                    </div>
                                                                                                    <div class="suggest-list-item suggest-message-LJeEWd"
                                                                                                        data-testid="suggest_message_item">
                                                                                                        <span
                                                                                                            class="title-nLMW1O suggest-list-item-title"
                                                                                                            dir="ltr">如何判断白噪音是否有版权？</span><span
                                                                                                            role="img"
                                                                                                            class="semi-icon semi-icon-default icon-gW60yM"><svg
                                                                                                                xmlns="http://www.w3.org/2000/svg"
                                                                                                                width="1em"
                                                                                                                height="1em"
                                                                                                                fill="none"
                                                                                                                viewBox="0 0 24 24">
                                                                                                                <path
                                                                                                                    fill="currentColor"
                                                                                                                    fill-rule="evenodd"
                                                                                                                    d="M12.793 3.793a1 1 0 0 1 1.414 0l7.5 7.5a1 1 0 0 1 0 1.414l-7.5 7.5a1 1 0 0 1-1.414-1.414L18.586 13H3a1 1 0 1 1 0-2h15.586l-5.793-5.793a1 1 0 0 1 0-1.414"
                                                                                                                    clip-rule="evenodd">
                                                                                                                </path>
                                                                                                            </svg></span>
                                                                                                    </div>
                                                                                                    <div class="suggest-list-item suggest-message-LJeEWd"
                                                                                                        data-testid="suggest_message_item">
                                                                                                        <span
                                                                                                            class="title-nLMW1O suggest-list-item-title"
                                                                                                            dir="ltr">推荐一些热门的白噪音视频文案。</span><span
                                                                                                            role="img"
                                                                                                            class="semi-icon semi-icon-default icon-gW60yM"><svg
                                                                                                                xmlns="http://www.w3.org/2000/svg"
                                                                                                                width="1em"
                                                                                                                height="1em"
                                                                                                                fill="none"
                                                                                                                viewBox="0 0 24 24">
                                                                                                                <path
                                                                                                                    fill="currentColor"
                                                                                                                    fill-rule="evenodd"
                                                                                                                    d="M12.793 3.793a1 1 0 0 1 1.414 0l7.5 7.5a1 1 0 0 1 0 1.414l-7.5 7.5a1 1 0 0 1-1.414-1.414L18.586 13H3a1 1 0 1 1 0-2h15.586l-5.793-5.793a1 1 0 0 1 0-1.414"
                                                                                                                    clip-rule="evenodd">
                                                                                                                </path>
                                                                                                            </svg></span>
                                                                                                    </div>
                                                                                                </div>
                                                                                                <div
                                                                                                    class="container-vixupL">
                                                                                                    <div class="banner-LADhRu"
                                                                                                        data-testid="after_message_download_desktop_button">
                                                                                                        <div
                                                                                                            class="flex items-center">
                                                                                                            <div
                                                                                                                class="avatar-wrap-Sweopk">
                                                                                                                <img src="data:image/png;base64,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"
                                                                                                                    style="width: 18px; height: 18px;">
                                                                                                            </div>
                                                                                                        </div>
                                                                                                        <div
                                                                                                            class="s-font-small text-s-color-text-secondary mr-4 ml-6">
                                                                                                            下载豆包电脑版，体验更强大的
                                                                                                            AI 能力</div>
                                                                                                        <span role="img"
                                                                                                            class="semi-icon semi-icon-default text-12 p-2"><svg
                                                                                                                xmlns="http://www.w3.org/2000/svg"
                                                                                                                width="1em"
                                                                                                                height="1em"
                                                                                                                fill="none"
                                                                                                                viewBox="0 0 24 24">
                                                                                                                <path
                                                                                                                    fill="currentColor"
                                                                                                                    fill-rule="evenodd"
                                                                                                                    d="M12.793 3.793a1 1 0 0 1 1.414 0l7.5 7.5a1 1 0 0 1 0 1.414l-7.5 7.5a1 1 0 0 1-1.414-1.414L18.586 13H3a1 1 0 1 1 0-2h15.586l-5.793-5.793a1 1 0 0 1 0-1.414"
                                                                                                                    clip-rule="evenodd">
                                                                                                                </path>
                                                                                                            </svg></span>
                                                                                                    </div>
                                                                                                </div>
                                                                                            </div>
                                                                                        </div>
                                                                                    </div>
                                                                                </div>
                                                                            </div>
                                                                        </div>
                                                                    </div>
                                                                </div>
                                                                <div class="top-lAPxtl">
                                                                    <div class="container-arOxqB chrome70-container"
                                                                        style="--right-side-width: 0px; --left-side-width: 0px; --center-content-max-width: 848px;">
                                                                        <div class="inner-FyM8gE top-item-HCGPwK"></div>
                                                                    </div>
                                                                </div>
                                                            </div>
                                                        </div>
                                                    </div>
                                                    <div class="container-arOxqB chrome70-container"
                                                        style="--right-side-width: 0px; --left-side-width: 0px; --center-content-max-width: 848px;">
                                                        <div class="inner-FyM8gE">
                                                            <div>
                                                                <div class="container-HRpMdH to-bottom-button-Bs3jaG">
                                                                    <span role="img"
                                                                        class="semi-icon semi-icon-default icon-W5bbS1"><svg
                                                                            xmlns="http://www.w3.org/2000/svg"
                                                                            width="1em" height="1em" fill="none"
                                                                            viewBox="0 0 24 24">
                                                                            <path fill="currentColor"
                                                                                d="M21.707 7.293a1 1 0 0 0-1.414 0L12 15.586 3.707 7.293a1 1 0 0 0-1.414 1.414L10.586 17a2 2 0 0 0 2.828 0l8.293-8.293a1 1 0 0 0 0-1.414">
                                                                            </path>
                                                                        </svg></span>
                                                                </div>
                                                            </div>
                                                        </div>
                                                    </div>
                                                    <div>
                                                    </div>
                                                </div>
                                            </div>
                                            <div class="footer-Wl2Pj7">
                                                <div class="container-arOxqB chrome70-container"
                                                    style="--right-side-width: 0px; --left-side-width: 0px; --center-content-max-width: 848px;">
                                                    <div class="inner-FyM8gE">
                                                        <div class="footer-Vgmfgx">
                                                            <div class="chat-footer-action-wrapper-jnLqQY invisible-3vuyk7"
                                                                data-testid="chat_footer_skill_bar">
                                                                <div class="flex-1 min-w-0 pt-10 pl-8 outline-none flex"
                                                                    aria-expanded="false" aria-haspopup="dialog"
                                                                    tabindex="0" aria-controls="b2lypg6"
                                                                    data-popupid="b2lypg6">
                                                                    <div class="bp5-overflow-list">
                                                                        <div
                                                                            class="skill-bar-item-wrap pr-6 skill-bar-button">
                                                                            <div class="skill-bar-item-lEBfE8 hover-highlight-b63SC1 hoverable-BHlIr5 activable-jsOe0W"
                                                                                data-testid="skill_bar_button_2">
                                                                                <div class="icon-CWGO4F"><span
                                                                                        role="img"
                                                                                        class="semi-icon semi-icon-default"><svg
                                                                                            xmlns="http://www.w3.org/2000/svg"
                                                                                            width="1em" height="1em"
                                                                                            fill="none"
                                                                                            viewBox="0 0 24 24">
                                                                                            <path fill="currentColor"
                                                                                                fill-rule="evenodd"
                                                                                                d="M5.122 8.242a.356.356 0 0 0 .355-.315c.167-.994.313-1.504.63-1.82.314-.316.822-.463 1.81-.63a.36.36 0 0 0 .325-.355.356.356 0 0 0-.325-.356c-.988-.167-1.496-.314-1.81-.63-.317-.316-.463-.826-.63-1.819A.356.356 0 0 0 5.122 2a.36.36 0 0 0-.357.316c-.167.993-.313 1.503-.629 1.82-.315.316-.822.463-1.808.63A.356.356 0 0 0 2 5.122c0 .193.147.332.326.356.988.166 1.496.31 1.81.624.316.314.462.825.63 1.826.029.178.17.314.356.314m14.42-2.05-2.383-2.383-1.229 1.23 2.382 2.382zm-2.49 2.49L14.668 6.3l-9.476 9.475 2.383 2.382zm1.368-6.134 2.383 2.382a1.784 1.784 0 0 1 0 2.523L8.655 19.6a1.8 1.8 0 0 1-.99.502l-4.017.618a.892.892 0 0 1-1.017-1.017l.618-4.017c.057-.375.233-.722.501-.99L15.898 2.548a1.783 1.783 0 0 1 2.522 0m.98 19.111a.46.46 0 0 1-.456.405.466.466 0 0 1-.459-.403c-.215-1.289-.403-1.945-.808-2.35-.405-.403-1.057-.587-2.328-.802a.464.464 0 0 1-.419-.456c0-.245.184-.434.422-.458 1.268-.215 1.92-.404 2.325-.81s.593-1.063.808-2.34a.466.466 0 0 1 .46-.407c.243 0 .421.176.456.408.214 1.276.402 1.932.808 2.339.406.406 1.058.595 2.328.81a.46.46 0 0 1 .419.458c0 .243-.185.43-.418.457-1.27.214-1.923.402-2.329.808-.405.407-.594 1.063-.808 2.341"
                                                                                                clip-rule="evenodd">
                                                                                            </path>
                                                                                        </svg></span></div>
                                                                                <div class="text-JSJKLD">帮我写作</div>
                                                                            </div>
                                                                        </div>
                                                                        <div class="bp5-overflow-list-spacer"></div>
                                                                    </div>
                                                                </div>
                                                            </div>
                                                            <div class="w-full h-0"></div>
                                                            <div class="w-full" data-testid="chat_input"
                                                                data-onboarding-id="chat_input">
                                                                <div class="w-full h-0" aria-label="skill-at-anchor"
                                                                    aria-expanded="false" aria-haspopup="dialog"
                                                                    tabindex="0" aria-controls="eyhm7tz"
                                                                    data-popupid="eyhm7tz"></div>
                                                                <div class="input-content-container-zs4WWA"
                                                                    data-testid="chat_input">
                                                                    <div
                                                                        class="popover-dqWeKB input-popover-_eegNS transition-exited-xCTNYR">
                                                                    </div>
                                                                    <div class="container-QrxCka guidance-input-yVXP1I">
                                                                        <div class="custom-area-wrapper-e6UKsv">
                                                                            <div class="placeholder-Kgrpqi"></div>
                                                                        </div>
                                                                        <div class="editor-container-yj5w_H"
                                                                            style="--custom-area-height: 0px;">
                                                                            <div class="editor-wrapper-AdiwSu">
                                                                                <div
                                                                                    class="container-Yy6Qj7 editor-u_GcDR textarea-_we01u custom-scrollbar-rtOU70 semi-input-textarea-wrapper">
                                                                                    <textarea dir="ltr" rows="1"
                                                                                        autocomplete="off"
                                                                                        data-testid="chat_input_input"
                                                                                        cols="20"
                                                                                        class="semi-input-textarea semi-input-textarea-autosize"
                                                                                        placeholder="发消息、输入 @ 或 / 选择技能"
                                                                                        style="height: 24px;"></textarea>
                                                                                </div>
                                                                            </div>
                                                                            <div class="bottom-wrapper-PqK2vl">
                                                                                <div class="left-tools-wrapper-INTHKl">
                                                                                    <div class="bp5-overflow-list overflow-list-NyrGXN"
                                                                                        style="--chat-input-tool-button-overflow-list-gap: 8px;">
                                                                                        <button tabindex="0"
                                                                                            data-testid="upload_file_button"
                                                                                            class="semi-button semi-button-primary samantha-button-Gqjh9l tertiary-a_ZJsN medium-MN8t8q icon-kJ70hQ icon-only-bBTFy7 button-VMDZon semi-button-with-icon semi-button-with-icon-only"
                                                                                            type="button"
                                                                                            aria-disabled="false"
                                                                                            aria-describedby="jvivjpk"
                                                                                            data-popupid="jvivjpk"><span
                                                                                                class="semi-button-content"><span
                                                                                                    role="img"
                                                                                                    class="semi-icon semi-icon-default block !text-16"><svg
                                                                                                        xmlns="http://www.w3.org/2000/svg"
                                                                                                        width="1em"
                                                                                                        height="1em"
                                                                                                        fill="none"
                                                                                                        viewBox="0 0 24 24">
                                                                                                        <path
                                                                                                            fill="currentColor"
                                                                                                            fill-rule="evenodd"
                                                                                                            d="M9.035 15.956a1.29 1.29 0 0 0 1.821-.004l6.911-6.911a3.15 3.15 0 0 0 0-4.457l-.034-.034a3.15 3.15 0 0 0-4.456 0l-7.235 7.234a5.031 5.031 0 0 0 7.115 7.115l6.577-6.577a1.035 1.035 0 0 1 1.463 1.464l-6.576 6.577A7.1 7.1 0 0 1 4.579 10.32l7.235-7.234a5.22 5.22 0 0 1 7.382 0l.034.034a5.22 5.22 0 0 1 0 7.383l-6.91 6.91a3.36 3.36 0 0 1-4.741.012l-.006-.005-.012-.011a3.346 3.346 0 0 1 0-4.732L12.76 7.48a1.035 1.035 0 0 1 1.464 1.463l-5.198 5.198a1.277 1.277 0 0 0 0 1.805z"
                                                                                                            clip-rule="evenodd">
                                                                                                        </path>
                                                                                                    </svg></span></span></button><input
                                                                                            data-testid="upload-file-input"
                                                                                            class="hidden" multiple=""
                                                                                            type="file"
                                                                                            accept=".pdf, .txt, .csv, .docx, .doc, .xlsx, .xls, .pptx, .ppt, .md, .mobi, .epub, .png, .jpeg, .jpg, .webp,"><button
                                                                                            data-checked="true"
                                                                                            data-testid="deep_think_select_button"
                                                                                            aria-expanded="false"
                                                                                            aria-haspopup="dialog"
                                                                                            tabindex="0"
                                                                                            class="semi-button semi-button-primary samantha-button-Gqjh9l tertiary-a_ZJsN medium-MN8t8q icon-kJ70hQ button-VMDZon active-yFXB5l semi-button-with-icon"
                                                                                            type="button"
                                                                                            aria-disabled="false"
                                                                                            aria-controls="tajz0o7"
                                                                                            data-popupid="tajz0o7"><span
                                                                                                class="semi-button-content"><span
                                                                                                    role="img"
                                                                                                    class="semi-icon semi-icon-default"><svg
                                                                                                        xmlns="http://www.w3.org/2000/svg"
                                                                                                        width="1em"
                                                                                                        height="1em"
                                                                                                        fill="none"
                                                                                                        viewBox="0 0 24 24">
                                                                                                        <path
                                                                                                            fill="currentColor"
                                                                                                            fill-rule="evenodd"
                                                                                                            d="M2.059 6.209c-.14-.932-.098-2.259.897-3.253.994-.995 2.321-1.037 3.253-.897.98.147 2.02.556 3.026 1.084.878.46 1.81 1.052 2.765 1.753a22 22 0 0 1 2.765-1.753c1.007-.527 2.046-.937 3.026-1.084.932-.14 2.259-.097 3.253.897s1.037 2.321.897 3.253c-.147.98-.557 2.02-1.084 3.026-.46.878-1.052 1.81-1.753 2.765l.055.075a6.2 6.2 0 0 0-2.86.22l.246-.295a33 33 0 0 0-2.165-2.38A33 33 0 0 0 12 7.455 33 33 0 0 0 9.62 9.62 33 33 0 0 0 7.455 12a33 33 0 0 0 2.165 2.38A33 33 0 0 0 12 16.545q.147-.121.294-.245a6.2 6.2 0 0 0-.219 2.859L12 19.104a22 22 0 0 1-2.766 1.754c-1.006.527-2.045.936-3.025 1.083-.932.14-2.259.098-3.253-.897-.995-.994-1.037-2.321-.897-3.253.147-.98.556-2.02 1.084-3.026A22 22 0 0 1 4.896 12a22 22 0 0 1-1.753-2.766C2.616 8.228 2.206 7.19 2.059 6.21m2.325-1.825c.892-.892 3.238-.1 5.969 1.816-.724.613-1.45 1.28-2.161 1.992a36 36 0 0 0-1.992 2.16c-1.916-2.73-2.708-5.076-1.816-5.968m0 15.232c-.892-.892-.1-3.238 1.816-5.969.613.724 1.28 1.449 1.992 2.16.712.713 1.437 1.38 2.161 1.993-2.73 1.916-5.077 2.708-5.97 1.816M15.808 8.192a36 36 0 0 1 1.992 2.16c1.915-2.73 2.708-5.076 1.816-5.968s-3.238-.1-5.969 1.816c.724.613 1.45 1.28 2.161 1.992"
                                                                                                            clip-rule="evenodd">
                                                                                                        </path>
                                                                                                        <path
                                                                                                            fill="currentColor"
                                                                                                            d="M12 14.019a2.02 2.02 0 1 0 0-4.04 2.02 2.02 0 0 0 0 4.04M19.512 18.989l-.99-2.63h-.035l-.999 2.63z">
                                                                                                        </path>
                                                                                                        <path
                                                                                                            fill="currentColor"
                                                                                                            fill-rule="evenodd"
                                                                                                            d="M24 18.5a5.5 5.5 0 1 1-11 0 5.5 5.5 0 0 1 11 0m-6.307-2.655a.87.87 0 0 1 1.614 0l1.912 4.755a.51.51 0 1 1-.949.372l-.449-1.177h-2.642l-.45 1.177a.51.51 0 1 1-.948-.372z"
                                                                                                            clip-rule="evenodd">
                                                                                                        </path>
                                                                                                    </svg></span><span
                                                                                                    class="semi-button-content-right"
                                                                                                    x-semi-prop="children">
                                                                                                    <div
                                                                                                        class="flex items-center">
                                                                                                        深度思考: 自动</div>
                                                                                                </span></span></button>
                                                                                        <div class="relative"><button
                                                                                                chatid="15911435049397762"
                                                                                                chattype="0"
                                                                                                data-testid="chat-input-all-skill-button"
                                                                                                aria-expanded="false"
                                                                                                aria-haspopup="dialog"
                                                                                                tabindex="0"
                                                                                                class="semi-button semi-button-primary samantha-button-Gqjh9l tertiary-a_ZJsN medium-MN8t8q icon-kJ70hQ tool-button-H7mj_a button-VMDZon semi-button-with-icon"
                                                                                                type="button"
                                                                                                aria-disabled="false"
                                                                                                aria-controls="78skz6i"
                                                                                                data-popupid="78skz6i"><span
                                                                                                    class="semi-button-content"><span
                                                                                                        role="img"
                                                                                                        class="semi-icon semi-icon-default !text-16"><svg
                                                                                                            xmlns="http://www.w3.org/2000/svg"
                                                                                                            width="1em"
                                                                                                            height="1em"
                                                                                                            fill="none"
                                                                                                            viewBox="0 0 24 24">
                                                                                                            <path
                                                                                                                fill="currentColor"
                                                                                                                fill-rule="evenodd"
                                                                                                                d="M17.377 11.625a.57.57 0 0 0 .569-.504c.267-1.592.502-2.41 1.007-2.917s1.319-.74 2.902-1.007a.576.576 0 0 0 .52-.57.57.57 0 0 0-.522-.57c-1.582-.269-2.395-.504-2.9-1.01-.505-.507-.74-1.324-1.007-2.914-.043-.289-.265-.508-.57-.508-.299 0-.524.219-.571.506-.268 1.592-.502 2.409-1.008 2.916-.504.506-1.316.741-2.897 1.01a.57.57 0 0 0-.525.57c0 .31.236.532.521.57 1.585.266 2.397.495 2.902 1 .505.503.74 1.32 1.007 2.926a.58.58 0 0 0 .572.502M4.25 2.125c-1.1 0-2 .9-2 2V9c0 1.1.9 2 2 2H9c1.1 0 2-.9 2-2V4.125c0-1.1-.9-2-2-2zm0 2H9V9H4.25zM13 15c0-1.1.9-2 2-2h4.75c1.1 0 2 .9 2 2v4.75c0 .85-.9 1.75-2 2H15c-1.1-.25-2-.9-2-2zm6.75 0H15v4.75h4.75zm-15.5-2c-1.1 0-2 .9-2 2v4.75c0 1.1.9 2 2 2H9c1.1 0 2-.9 2-2V15c0-1.1-.9-2-2-2zm0 2H9v4.75H4.25z"
                                                                                                                clip-rule="evenodd">
                                                                                                            </path>
                                                                                                        </svg></span><span
                                                                                                        class="semi-button-content-right"
                                                                                                        x-semi-prop="children">
                                                                                                        <div
                                                                                                            class="flex items-center">
                                                                                                            技能</div>
                                                                                                    </span></span></button>
                                                                                        </div>
                                                                                        <div
                                                                                            class="bp5-overflow-list-spacer">
                                                                                        </div>
                                                                                    </div>
                                                                                </div>
                                                                                <div class="tools-placeholder-QV9wFb">
                                                                                </div>
                                                                                <div class="right-tools-wrapper-HlP9ga">
                                                                                    <div class="container-T4Zbge">
                                                                                        <div class="left-area-H3i4EB">
                                                                                            <div
                                                                                                class="flex items-center">
                                                                                                <div
                                                                                                    class="container-TBcedY">
                                                                                                    <div aria-expanded="false"
                                                                                                        aria-haspopup="dialog"
                                                                                                        class=""
                                                                                                        tabindex="0"
                                                                                                        aria-controls="jasf7nd"
                                                                                                        data-popupid="jasf7nd">
                                                                                                        <div class="wrapper-sdben9 tool-button-H7mj_a"
                                                                                                            data-testid="screenshot-button"
                                                                                                            tabindex="0"
                                                                                                            aria-describedby="1aj7u5l"
                                                                                                            data-popupid="1aj7u5l">
                                                                                                            <span
                                                                                                                role="img"
                                                                                                                class="semi-icon semi-icon-default screenshotIcon-M7WJ10"><svg
                                                                                                                    xmlns="http://www.w3.org/2000/svg"
                                                                                                                    width="1em"
                                                                                                                    height="1em"
                                                                                                                    fill="none"
                                                                                                                    viewBox="0 0 24 24">
                                                                                                                    <path
                                                                                                                        fill="currentColor"
                                                                                                                        fill-rule="evenodd"
                                                                                                                        d="M18.042 1.706a1 1 0 0 0-1.392.245l-4.74 6.77-4.74-6.77A1 1 0 0 0 5.53 3.098l5.158 7.366-2.715 3.878a4.002 4.002 0 0 0-3.697 7.023 4 4 0 0 0 5.335-5.876l2.297-3.281 2.298 3.28a4.002 4.002 0 0 0 5.335 5.877 4 4 0 0 0-3.697-7.023l-2.715-3.878 5.158-7.366a1 1 0 0 0-.246-1.392M8.21 19.236a2 2 0 1 0-3.277-2.294 2 2 0 0 0 3.277 2.294m7.4 0a2 2 0 1 1 3.277-2.295 2 2 0 0 1-3.276 2.295"
                                                                                                                        clip-rule="evenodd">
                                                                                                                    </path>
                                                                                                                </svg></span>
                                                                                                        </div>
                                                                                                    </div>
                                                                                                </div>
                                                                                                <div
                                                                                                    class="container-YxRp9m tool-button-H7mj_a">
                                                                                                    <div data-testid="asr_btn"
                                                                                                        class="mic-container-cr1fU5 cursor-pointer"
                                                                                                        tabindex="0"
                                                                                                        aria-describedby="r23ff53"
                                                                                                        data-popupid="r23ff53">
                                                                                                        <span role="img"
                                                                                                            class="semi-icon semi-icon-default icon-mic-S8J9fm"><svg
                                                                                                                xmlns="http://www.w3.org/2000/svg"
                                                                                                                width="1em"
                                                                                                                height="1em"
                                                                                                                fill="none"
                                                                                                                viewBox="0 0 24 24">
                                                                                                                <path
                                                                                                                    fill="currentColor"
                                                                                                                    fill-rule="evenodd"
                                                                                                                    d="M12 2.5A2.5 2.5 0 0 1 14.5 5v6a2.5 2.5 0 0 1-5 0V5A2.5 2.5 0 0 1 12 2.5M7.5 5a4.5 4.5 0 0 1 9 0v6a4.5 4.5 0 1 1-9 0zm-2 4a1 1 0 0 0-2 0v2c0 4.213 3.26 7.928 7.5 8.44V21H7.3a1 1 0 1 0 0 2h9.4a1 1 0 1 0 0-2H13v-1.56c4.24-.512 7.5-4.227 7.5-8.44V9a1 1 0 1 0-2 0v2c0 3.46-2.915 6.5-6.5 6.5S5.5 14.46 5.5 11z"
                                                                                                                    clip-rule="evenodd">
                                                                                                                </path>
                                                                                                            </svg></span>
                                                                                                    </div>
                                                                                                </div>
                                                                                            </div>
                                                                                        </div>
                                                                                        <div
                                                                                            class="splitLineWrapper-AjtWJo">
                                                                                            <div
                                                                                                class="splitLine-HjMFiZ">
                                                                                            </div>
                                                                                        </div>
                                                                                        <div class="right-area-zo66jb">
                                                                                            <div class="container-HayrIA break-btn-Rv8NnA !hidden"
                                                                                                data-testid="chat_input_local_break_button"
                                                                                                tabindex="0"
                                                                                                aria-describedby="rv8m1f1"
                                                                                                data-popupid="rv8m1f1">
                                                                                                <span role="img"
                                                                                                    class="semi-icon semi-icon-default icon-ue0CiT"><svg
                                                                                                        xmlns="http://www.w3.org/2000/svg"
                                                                                                        width="1em"
                                                                                                        height="1em"
                                                                                                        fill="none"
                                                                                                        viewBox="0 0 24 24">
                                                                                                        <path
                                                                                                            fill="currentColor"
                                                                                                            fill-rule="evenodd"
                                                                                                            d="M12 23c6.075 0 11-4.925 11-11S18.075 1 12 1 1 5.925 1 12s4.925 11 11 11m0-20a9 9 0 1 1 0 18 9 9 0 0 1 0-18m-2 5.5A1.5 1.5 0 0 0 8.5 10v4a1.5 1.5 0 0 0 1.5 1.5h4a1.5 1.5 0 0 0 1.5-1.5v-4A1.5 1.5 0 0 0 14 8.5z"
                                                                                                            clip-rule="evenodd">
                                                                                                        </path>
                                                                                                    </svg></span>
                                                                                            </div>
                                                                                            <div
                                                                                                class="container-LQV0KD send-btn-wrapper">
                                                                                                <span class=""
                                                                                                    style="display: inline-block; cursor: not-allowed;"
                                                                                                    tabindex="0"
                                                                                                    aria-describedby="15kpxzr"
                                                                                                    data-popupid="15kpxzr"><button
                                                                                                        disabled=""
                                                                                                        id="flow-end-msg-send"
                                                                                                        aria-disabled="true"
                                                                                                        aria-label="发送"
                                                                                                        data-testid="chat_input_send_button"
                                                                                                        class="semi-button semi-button-disabled semi-button-primary-disabled send-btn-gNkciw semi-button-with-icon semi-button-with-icon-only"
                                                                                                        type="button"
                                                                                                        style="pointer-events: none;"><span
                                                                                                            class="semi-button-content"><span
                                                                                                                role="img"
                                                                                                                class="semi-icon semi-icon-default send-btn-icon-g2PbME"><svg
                                                                                                                    xmlns="http://www.w3.org/2000/svg"
                                                                                                                    width="1em"
                                                                                                                    height="1em"
                                                                                                                    fill="none"
                                                                                                                    viewBox="0 0 24 24">
                                                                                                                    <path
                                                                                                                        fill="currentColor"
                                                                                                                        d="m3.543 8.883 7.042-7.047a2 2 0 0 1 2.828 0l7.043 7.046a1 1 0 0 1 0 1.415l-.701.701a1 1 0 0 1-1.414 0L13.3 5.956v15.792a1 1 0 0 1-1 1h-.99a1 1 0 0 1-1-1V6.342l-4.654 4.656a1 1 0 0 1-1.414 0l-.7-.7a1 1 0 0 1 0-1.415">
                                                                                                                    </path>
                                                                                                                </svg></span></span></button></span>
                                                                                            </div>
                                                                                        </div>
                                                                                    </div>
                                                                                </div>
                                                                            </div>
                                                                        </div>
                                                                    </div>
                                                                </div>
                                                                <div>
                                                                </div>
                                                            </div>
                                                            <div class="h-12"></div>
                                                        </div>
                                                    </div>
                                                </div>
                                            </div>
                                            <div class="drop-area-UShWp0">
                                                <div class="w-full h-full border-box flex items-center justify-center border-[0.5px] border-dashed border-[#0000004D] rounded-16 bg-[#FFFFFFcc]"
                                                    style="backdrop-filter: blur(4px);">
                                                    <div class="max-w-360 flex flex-col items-center"
                                                        data-testid="file_drop_area"><img
                                                            src="//lf-flow-web-cdn.doubao.com/obj/flow-doubao/doubao/web/static/image/intro.f431d8b2.png"
                                                            class="w-140 h-120">
                                                        <div
                                                            class="mt-8 s-font-h2 text-[var(--s-color-text-static-black-primary)]">
                                                            在此处拖放文件</div>
                                                        <div
                                                            class="mt-4 s-font-small text-[var(--s-color-text-static-black-tertiary)] text-center">
                                                            文件数量：最多 50 个, 文件类型：pdf, txt, csv, docx, doc, xlsx, xls,
                                                            pptx, ppt, md, mobi, epub</div>
                                                    </div>
                                                </div>
                                            </div>
                                        </div>
                                    </div>
                                </main>
                            </div>
                            <aside data-testid="samantha_layout_right_side"
                                class="right-side-rWLnok right-side--expand-off-ZCJFny transition-transform duration-500"
                                style="--left-side-width: 0px; --sash-pct: calc(35vw + var(--left-side-width));">
                                <div data-testid="canvas_panel_container" class="container-outer-PoCILM">
                                    <div class="container-lYUJLU">
                                        <div class="container-inner-__4VjI">
                                            <div class="w-full h-full flex flex-col overflow-hidden">
                                                <div
                                                    class="flex justify-end items-center h-56 px-16 relative flex-shrink-0">
                                                    <button
                                                        class="semi-button semi-button-primary semi-button-borderless w-32 h-32 p-0 rounded-s-radius-xs semi-button-with-icon semi-button-with-icon-only"
                                                        type="button" aria-disabled="false"><span
                                                            class="semi-button-content"><span role="img"
                                                                class="semi-icon semi-icon-default text-20 p-3 text-s-color-text-secondary"><svg
                                                                    xmlns="http://www.w3.org/2000/svg" width="1em"
                                                                    height="1em" fill="none" viewBox="0 0 24 24">
                                                                    <path fill="currentColor"
                                                                        d="M20.307 20.307a.997.997 0 0 0 .003-1.412l-6.845-6.844 6.845-6.845a.997.997 0 0 0-.003-1.412.997.997 0 0 0-1.412-.002l-6.844 6.844-6.845-6.845a.997.997 0 0 0-1.412.003.997.997 0 0 0-.002 1.412l6.844 6.844-6.845 6.845a.997.997 0 0 0 .003 1.412.997.997 0 0 0 1.412.003l6.844-6.845 6.845 6.845a.997.997 0 0 0 1.412-.003">
                                                                    </path>
                                                                </svg></span></span></button>
                                                    <div class="absolute w-[200%] h-[200%] top-0 left-0 pointer-events-none"
                                                        style="transform: scale(0.5); transform-origin: 0px 0px 0px; border-bottom: 1px solid var(--s-color-border-tertiary, rgba(0, 0, 0, 0.08));">
                                                    </div>
                                                </div>
                                                <div class="flex-1 min-h-60 flex flex-col items-center justify-center">
                                                    <div class="semi-spin semi-spin-middle"
                                                        style="--semi-color-primary: #00000080;">
                                                        <div class="semi-spin-wrapper"><svg width="48" height="48"
                                                                viewBox="0 0 36 36" version="1.1"
                                                                xmlns="http://www.w3.org/2000/svg" aria-hidden="true"
                                                                data-icon="spin">
                                                                <defs>
                                                                    <linearGradient x1="0%" y1="100%" x2="100%"
                                                                        y2="100%" id="linearGradient-1">
                                                                        <stop stop-color="currentColor" stop-opacity="0"
                                                                            offset="0%"></stop>
                                                                        <stop stop-color="currentColor"
                                                                            stop-opacity="0.50" offset="39.9430698%">
                                                                        </stop>
                                                                        <stop stop-color="currentColor" offset="100%">
                                                                        </stop>
                                                                    </linearGradient>
                                                                </defs>
                                                                <g stroke="none" stroke-width="1" fill="none"
                                                                    fill-rule="evenodd">
                                                                    <rect fill-opacity="0.01" fill="none" x="0" y="0"
                                                                        width="36" height="36"></rect>
                                                                    <path
                                                                        d="M34,18 C34,9.163444 26.836556,2 18,2 C11.6597233,2 6.18078805,5.68784135 3.59122325,11.0354951"
                                                                        stroke="url(#linearGradient-1)" stroke-width="4"
                                                                        stroke-linecap="round"></path>
                                                                </g>
                                                            </svg></div>
                                                        <div class="semi-spin-children" x-semi-prop="children"></div>
                                                    </div>
                                                </div>
                                            </div>
                                        </div>
                                        <div class="container-footer-rlbyFI"></div>
                                    </div>
                                </div>
                            </aside>
                        </div>
                    </div>
                </div>
                <div class="flow-web-root-skeleton">
                    <div id="chat-route-layout" data-testid="chat-route-layout"
                        class="w-full h-full flex overflow-hidden bg-s-color-bg-body fixed inset-0"
                        style="--max-width-layout-container-width: 100vw; --max-width-layout-large-padding: 24px; --max-width-layout-small-padding: 16px;">
                        <div class="flex-1 flex relative main-with-nav-qlflaM">
                            <nav data-testid="chat_route_layout_leftside_nav"
                                class="left-side-FUs9jX left-side__expand-CDvDNF left-side-sm-fixed-msV8km">
                                <aside class="sidebar-e9lmui">
                                    <div class="h-36 flex relative items-center overflow-visible px-4 opacity-[0.1]">
                                        <div class="h-36 w-36 rounded-full flex-shrink-0 mr-8 skeleton-xk9Feu"></div>
                                        <div class="grow overflow-hidden">
                                            <div class="h-24 rounded-8 w-40 skeleton-xk9Feu"></div>
                                        </div>
                                    </div>
                                    <div class="h-40 rounded-12 mt-16 mb-6 skeleton-xk9Feu" style="opacity: 0.1;"></div>
                                    <div class="h-32 flex relative rounded-10 items-center overflow-visible pl-27"
                                        style="opacity: 0.09;">
                                        <div class="grow overflow-hidden">
                                            <div class="h-20 rounded-8 skeleton-xk9Feu"></div>
                                        </div>
                                    </div>
                                    <div class="h-32 flex relative rounded-10 items-center overflow-visible pl-27"
                                        style="opacity: 0.08;">
                                        <div class="grow overflow-hidden">
                                            <div class="h-20 rounded-8 skeleton-xk9Feu"></div>
                                        </div>
                                    </div>
                                    <div class="h-32 flex relative rounded-10 items-center overflow-visible pl-27"
                                        style="opacity: 0.07;">
                                        <div class="grow overflow-hidden">
                                            <div class="h-20 rounded-8 skeleton-xk9Feu"></div>
                                        </div>
                                    </div>
                                    <div class="h-32 flex relative rounded-10 items-center overflow-visible pl-27"
                                        style="opacity: 0.06;">
                                        <div class="grow overflow-hidden">
                                            <div class="h-20 rounded-8 skeleton-xk9Feu"></div>
                                        </div>
                                    </div>
                                    <div class="h-32 flex relative rounded-10 items-center overflow-visible pl-27"
                                        style="opacity: 0.05;">
                                        <div class="grow overflow-hidden">
                                            <div class="h-20 rounded-8 skeleton-xk9Feu"></div>
                                        </div>
                                    </div>
                                </aside>
                            </nav>
                            <main data-container-name="main"
                                class="flex-1 min-w-0 flex items-stretch relative main-container-XWG2HU center-bg-PFaXD4">
                                <div data-testid="immersive_side_bar_chat"
                                    class="flex relative w-full h-full overflow-hidden justify-center"
                                    sidebar-visible="false" dir="ltr">
                                    <div class="container-pQp8GY flex-1 min-w-0">
                                        <div class="header-bZwrab">
                                            <div class="relative">
                                                <div
                                                    class="container-W2g3Q4 absolute z-10 pointer-events-none simple-header-GjW5hT">
                                                    <div class="inner-ziqSCo">
                                                        <div class="left-aEZQaL flex-1 !min-w-0 overflow-hidden">
                                                            <div class="semi-space pl-20 pointer-events-auto w-full empty:hidden semi-space-align-center semi-space-horizontal"
                                                                style="gap: 12px;" x-semi-prop="children"><button
                                                                    data-testid="siderbar_closed_status_btn"
                                                                    class="semi-button semi-button-primary semi-button-borderless w-28 h-28 p-0 rounded-s-radius-xs semi-button-with-icon semi-button-with-icon-only"
                                                                    type="button" aria-disabled="false"><span
                                                                        class="semi-button-content"><span role="img"
                                                                            class="semi-icon semi-icon-default text-20 text-s-color-text-secondary"><svg
                                                                                xmlns="http://www.w3.org/2000/svg"
                                                                                width="1em" height="1em" fill="none"
                                                                                viewBox="0 0 24 24">
                                                                                <path fill="currentColor"
                                                                                    fill-rule="evenodd"
                                                                                    d="M21 5H11v14h10zM3 5h6v14H3zm0-2a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h18a2 2 0 0 0 2-2V5a2 2 0 0 0-2-2zm2 4.25a.75.75 0 0 0 0 1.5h2a.75.75 0 0 0 0-1.5zm-.75 3.5A.75.75 0 0 1 5 10h2a.75.75 0 0 1 0 1.5H5a.75.75 0 0 1-.75-.75m.75 2a.75.75 0 0 0 0 1.5h2a.75.75 0 0 0 0-1.5z"
                                                                                    clip-rule="evenodd"></path>
                                                                            </svg></span></span></button><button
                                                                    class="py-6 pl-8 pr-10 rounded-16 flex items-center bg-s-color-bg-body text-s-color-brand-primary-default whitespace-nowrap cursor-pointer hover:text-s-color-text-invert-intact-primary create-chat-eoxiW5"><span
                                                                        role="img"
                                                                        class="semi-icon semi-icon-default text-12 p-2 mr-4"><svg
                                                                            xmlns="http://www.w3.org/2000/svg"
                                                                            width="1em" height="1em" fill="none"
                                                                            viewBox="0 0 24 24">
                                                                            <path fill="currentColor"
                                                                                d="M12 2a1 1 0 0 0-1 1v8H3a1 1 0 1 0 0 2h8v8a1 1 0 1 0 2 0v-8h8a1 1 0 1 0 0-2h-8V3a1 1 0 0 0-1-1">
                                                                            </path>
                                                                        </svg></span>
                                                                    <p class="s-font-xs-strong">新对话</p>
                                                                </button>
                                                                <div
                                                                    style="width: 1px; height: 30px; background-color: var(--s-color-border-secondary, rgba(0, 0, 0, 0.12));">
                                                                </div>
                                                                <div>
                                                                    <div
                                                                        class="w-full h-full flex flex-col jusitfy-center">
                                                                        <div
                                                                            class="-ml-4 text-s-color-text-primary s-font-small-strong box-border">
                                                                            <div
                                                                                class="px-4 w-fit max-w-full flex items-center justify-start rounded-s-radius-xxs hover:bg-s-color-bg-trans cursor-pointer select-none hover:u-hover-show-parent-CigIit">
                                                                                <div class="truncate">分析爆款视频</div><span
                                                                                    role="img"
                                                                                    class="semi-icon semi-icon-default block !text-14 p-2 ml-2 flex-shrink-0 text-s-color-text-quaternary u-hover-show-child-PJaPFm"><svg
                                                                                        xmlns="http://www.w3.org/2000/svg"
                                                                                        width="1em" height="1em"
                                                                                        fill="none" viewBox="0 0 24 24">
                                                                                        <path fill="currentColor"
                                                                                            fill-rule="evenodd"
                                                                                            d="m18.151 3.814-.715.716 1.134 1.134.715-.716zm-8.046 8.047 6.27-6.27 1.134 1.134-6.27 6.27-1.4.266zm-.667 3.512 2.174-.414a2 2 0 0 0 1.041-.55l8.754-8.754a1 1 0 0 0 0-1.414l-2.549-2.548a1 1 0 0 0-1.414 0l-8.753 8.753a2 2 0 0 0-.55 1.041l-.414 2.175-.027.144-.237 1.246a.5.5 0 0 0 .584.585l1.246-.237.144-.027M7.444 3.253c2.223-.846 4.838-.778 7.16.301l-1.535 1.534c-1.646-.574-3.407-.54-4.915.034-2.474.94-4.336 3.362-3.744 7.212.446 2.895 2.184 4.882 4.184 6.19 2.023 1.322 4.231 1.891 5.39 1.964a1 1 0 1 1-.124 1.996c-1.508-.094-4.05-.776-6.36-2.286-2.333-1.526-4.512-3.955-5.066-7.56-.736-4.78 1.652-8.11 5.01-9.386m6.854 15.725c-2.242-.28-4.011-1.304-5.21-2.317l2.802-.51a7.8 7.8 0 0 0 2.62.838c1.859.088 3.008-.236 3.703-.688.67-.436 1.024-1.059 1.162-1.839.233-1.323-.185-2.996-.809-4.433l1.488-1.537c.865 1.726 1.668 4.178 1.29 6.317-.216 1.229-.83 2.38-2.04 3.168-1.181.768-2.813 1.114-4.932 1.008l-.037-.002z"
                                                                                            clip-rule="evenodd"></path>
                                                                                    </svg></span>
                                                                                <div class="flex-1"></div>
                                                                            </div>
                                                                        </div>
                                                                        <div
                                                                            class="w-full flex s-font-xxs items-center text-s-color-text-tertiary truncate">
                                                                            内容由 AI 生成</div>
                                                                    </div>
                                                                </div>
                                                                <div class="flex-1 min-w-0"></div>
                                                            </div>
                                                        </div>
                                                        <div class="right-Qq5rMz">
                                                            <div class="semi-space pr-16 pointer-events-auto semi-space-align-center semi-space-horizontal semi-space-tight-horizontal semi-space-tight-vertical"
                                                                x-semi-prop="children"><button
                                                                    data-testid="thread_share_btn_right_side"
                                                                    aria-describedby="5rrj537" tabindex="0"
                                                                    data-popupid="5rrj537"
                                                                    class="semi-button semi-button-primary semi-button-size-small semi-button-light container-G2_qkq size-small-XcNWdw theme-borderless-GZK9FJ !w-40 !h-40 !rounded-4 after:bg-black share-btn-K3IhBo botButton-sctORC hoverable-z11eml set-svg-full-GYIMUI semi-button-with-icon semi-button-with-icon-only"
                                                                    type="button" aria-disabled="false"><span
                                                                        class="semi-button-content"><span role="img"
                                                                            class="semi-icon semi-icon-default"><svg
                                                                                xmlns="http://www.w3.org/2000/svg"
                                                                                width="1em" height="1em" fill="none"
                                                                                viewBox="0 0 24 24">
                                                                                <path fill="currentColor"
                                                                                    fill-rule="evenodd"
                                                                                    d="M12.719 13.833v3.64l7.641-5.872.264-.203-.264-.203-7.641-5.884v3.185l-1.688.302c-4.095.732-6.716 3.722-7.625 7.786q.668-.605 1.457-1.078c1.647-.983 3.551-1.433 5.693-1.553zM10.67 6.781c-6.405 1.144-9.6 6.714-9.669 12.991a19 19 0 0 0 .006.713c.012.458.018.686.062.806a.767.767 0 0 0 1.248.29c.093-.087.23-.346.502-.865a12 12 0 0 1 .232-.422c1.307-2.267 3.043-3.526 5.571-4.043.632-.13 1.312-.213 2.048-.254v2.512c0 .89 0 1.335.155 1.583.206.331.582.517.97.478.291-.029.643-.3 1.348-.84l8.465-6.506c.717-.55 1.075-.826 1.234-1.147.21-.428.21-.93 0-1.357-.157-.321-.516-.597-1.232-1.148l-8.466-6.52c-.705-.542-1.057-.813-1.348-.842a1.02 1.02 0 0 0-.971.478c-.155.248-.155.692-.155 1.58z"
                                                                                    clip-rule="evenodd"></path>
                                                                            </svg></span></span></button>
                                                                <div>
                                                                    <div class="container-UQdht2"
                                                                        style="--var-arrow-right: 47px;"
                                                                        data-testid="chat_header_download_client">
                                                                        <div class="relative" aria-expanded="false"
                                                                            aria-haspopup="dialog" tabindex="0"
                                                                            aria-controls="kmuchiz"
                                                                            data-popupid="kmuchiz"><button
                                                                                class="semi-button semi-button-primary samantha-button-Gqjh9l tertiary-a_ZJsN medium-MN8t8q icon-kJ70hQ !pr-14 !rounded-12 border-0 flex items-center justify-center text-s-font-base-strong btn-WcWsSK semi-button-with-icon"
                                                                                type="button"
                                                                                aria-disabled="false"><span
                                                                                    class="semi-button-content"><span
                                                                                        role="img"
                                                                                        class="semi-icon semi-icon-default icon-white-c3EP_w text-20 mac-icon"><svg
                                                                                            xmlns="http://www.w3.org/2000/svg"
                                                                                            width="1em" height="1em"
                                                                                            fill="none"
                                                                                            viewBox="0 0 16 16">
                                                                                            <path fill="currentColor"
                                                                                                d="M10.845 3.623q.159 0 .493.038.34.03.773.167.432.135.88.44.447.302.826.848a8 8 0 0 0-.288.205 4 4 0 0 0-.554.53 3.2 3.2 0 0 0-.545.872q-.228.524-.228 1.25 0 .835.288 1.41a3.3 3.3 0 0 0 .682.933q.394.356.698.523.31.16.333.167-.008.03-.114.34-.105.304-.333.789a7 7 0 0 1-.576 1 15 15 0 0 1-.675.887 3.2 3.2 0 0 1-.75.69 1.6 1.6 0 0 1-.91.273 2.1 2.1 0 0 1-.659-.091 4 4 0 0 1-.523-.212 4 4 0 0 0-.538-.205 2.5 2.5 0 0 0-.735-.09q-.576 0-.963.15-.38.16-.72.311a2 2 0 0 1-.804.152q-.705 0-1.243-.56a13 13 0 0 1-1.091-1.342 8.5 8.5 0 0 1-.788-1.433 10 10 0 0 1-.569-1.72A8 8 0 0 1 2 8.124q0-1.455.553-2.448.555-.993 1.418-1.5a3.5 3.5 0 0 1 1.796-.508q.493 0 .925.159.44.158.818.326a1.8 1.8 0 0 0 .69.159q.296 0 .697-.167.402-.174.887-.349a3.2 3.2 0 0 1 1.061-.174m-.53-1.228a3.1 3.1 0 0 1-.955.766q-.57.303-1.077.303a1 1 0 0 1-.204-.023l-.023-.106a2 2 0 0 1-.007-.167q0-.576.25-1.122.249-.545.576-.91A3.3 3.3 0 0 1 9.89.342Q10.512.023 11.08 0q.023.129.023.296 0 .584-.22 1.137a3.6 3.6 0 0 1-.568.962">
                                                                                            </path>
                                                                                        </svg></span><span
                                                                                        class="semi-button-content-right"
                                                                                        x-semi-prop="children">下载电脑版</span></span></button>
                                                                        </div>
                                                                    </div>
                                                                </div><button data-testid="to_login_button"
                                                                    class="semi-button semi-button-primary samantha-button-Gqjh9l secondary-ra2OFJ medium-MN8t8q login-btn-header-A2xiZs"
                                                                    type="button" aria-disabled="false"><span
                                                                        class="semi-button-content"
                                                                        x-semi-prop="children">登录</span></button>
                                                            </div>
                                                        </div>
                                                    </div>
                                                </div>
                                            </div>
                                        </div>
                                        <div class="inter-rWzItm">
                                            <div data-table-spillover="true"
                                                class="message-list-V8qfyv table-spillover-FGChQM slide-up-DojkpW opacity-0 transition-opacity duration-400 opacity-100">
                                                <div data-testid="scroll_view"
                                                    class="scroll-view-XcV8YY container-kbJd0r reverse-l21piI">
                                                    <div class="content-t1_P48">
                                                        <div class="scrollable-LNO7hx reverse-R2hqfx show-scrollbar-ghFI1k"
                                                            data-testid="message-list">
                                                            <div class="bottom-CNMEPb">
                                                                <div class="container-arOxqB chrome70-container"
                                                                    style="--right-side-width: 0px; --left-side-width: 0px; --center-content-max-width: 848px;">
                                                                    <div class="inner-FyM8gE bottom-item-zygHJp">
                                                                        <div class="bottom-placeholder-yk2HVu"></div>
                                                                    </div>
                                                                </div>
                                                                <div class="container-gTazL1"
                                                                    style="height: min(100%, 50px);"></div>
                                                            </div>
                                                            <div class="inter-jQQQ8P">
                                                                <div class="container-PrUkKo">
                                                                    <div class="item-hGGxLi">
                                                                        <div class="container-arOxqB chrome70-container"
                                                                            style="--right-side-width: 0px; --left-side-width: 0px; --center-content-max-width: 848px;">
                                                                            <div class="inner-FyM8gE inner-item-swzCut"
                                                                                data-target-id="message-box-target-id"
                                                                                data-testid="union_message">
                                                                                <div data-testid="message-block-container"
                                                                                    class="message-block-container-aFugD6"
                                                                                    style="--message-block-container-inline-width: 793.0333251953125px;">
                                                                                    <div data-testid="send_message"
                                                                                        class="flex flex-row w-full justify-end w-full max-w-full s-font-base text-s-color-text-secondary p-0 rounded-s-radius-s bg-transparent data-[attr=select-mode]:-mt-10 data-[attr=select-mode]:py-10 data-[attr=select-mode]:px-16 data-[attr=select-mode]:sm:p-10 data-[attr=select-mode]:hover:bg-s-color-bg-base data-[attr=select-mode]:hover:rounded-s-radius-xs data-[attr=select-mode]:has-[:checked]:bg-s-color-bg-trans data-[attr=select-mode]:has-[:checked]:rounded-s-radius-xs data-[attr=select-mode]:pointer-events-none">
                                                                                        <div
                                                                                            class="flex flex-col flex-grow max-w-full min-w-0">
                                                                                            <div data-testid="message_content"
                                                                                                data-plugin-identifier="Symbol(infra:send-message-box:text)"
                                                                                                class="flex flex-row w-full justify-end"
                                                                                                data-message-id="15877655854852098">
                                                                                                <div data-testid="message_text_content"
                                                                                                    class="container-ZzKwSY bg-s-color-bg-trans rounded-s-radius-s text-s-color-text-secondary s-font-base sm:text-15 max-w-450 px-16 py-9 w-fit min-w-0 !text-[length:var(--message-send-text-content-font-size,16px)]">
                                                                                                    <a class="link-ZNPgAX link-D9Wif2"
                                                                                                        href="https://www.douyin.com/video/7514323799211756863"
                                                                                                        target="_blank">https://www.douyin.com/video/7514323799211756863</a>提取文案，给出爆款原因分析。以JSON格式返回{“文案”：“xxxx”,“爆款原因分析”:“XXX”}
                                                                                                </div>
                                                                                            </div>
                                                                                            <div class="answer-action-bar-pgm2JD hide-nrkYp3 answer-action-bar flex flex-col justify-end"
                                                                                                data-testid="message_action_bar">
                                                                                            </div>
                                                                                        </div>
                                                                                    </div>
                                                                                </div>
                                                                            </div>
                                                                        </div>
                                                                    </div>
                                                                </div>
                                                                <div class="container-PrUkKo">
                                                                    <div class="item-hGGxLi">
                                                                        <div class="container-arOxqB chrome70-container"
                                                                            style="--right-side-width: 0px; --left-side-width: 0px; --center-content-max-width: 848px;">
                                                                            <div class="inner-FyM8gE inner-item-swzCut"
                                                                                data-target-id="message-box-target-id"
                                                                                data-testid="union_message">
                                                                                <div data-testid="message-block-container"
                                                                                    class="message-block-container-aFugD6"
                                                                                    style="--message-block-container-inline-width: 793.0333251953125px;">
                                                                                    <div data-testid="receive_message"
                                                                                        class="flex flex-row w-full w-full max-w-full s-font-base text-s-color-text-secondary p-0 rounded-s-radius-s bg-transparent group data-[attr=select-mode]:-mt-10 data-[attr=select-mode]:py-10 data-[attr=select-mode]:px-16 data-[attr=select-mode]:sm:p-10 data-[attr=select-mode]:hover:bg-s-color-bg-base data-[attr=select-mode]:hover:rounded-s-radius-xs data-[attr=select-mode]:has-[:checked]:bg-s-color-bg-trans data-[attr=select-mode]:has-[:checked]:rounded-s-radius-xs data-[attr=select-mode]:pointer-events-none">
                                                                                        <div
                                                                                            class="flex flex-col flex-grow max-w-full min-w-0">
                                                                                            <div data-testid="message_content"
                                                                                                data-message-id="15877655854852610"
                                                                                                class="flex flex-row w-full">
                                                                                                <div data-plugin-identifier="Symbol(infra:receive-message-box:text)"
                                                                                                    class="w-full">
                                                                                                    <div data-testid="message_text_content"
                                                                                                        theme-mode="light"
                                                                                                        class="container-ZYIsnH flow-markdown-body theme-samantha-Nbr9UN"
                                                                                                        dir="ltr"
                                                                                                        data-show-indicator="false">
                                                                                                        <div
                                                                                                            class="auto-hide-last-sibling-br paragraph-JOTKXA paragraph-element br-paragraph-space">
                                                                                                            {"文案":"用一顿饭换第一桶金。就这么一个特别简单的动作就能赚到钱，我告诉你该怎么做。这是一个真实的案例，上周末的时候内部视频会议，很多老伙计都知道，有个老伙计分享了一个她赚点小钱的案例。她自己也没想到，在国外的网站上看到了一个叫白噪音，觉得这个特别好，就在国内的网站上搜，找半天找不着，好不容易找着了。找着了以后突然想，别人是不是也会遇到？她就把自己在网上搜到一些没有版权的白噪音打包了，打包了以后随手挂到某宝上了，结果也没做推广，用户就来了越来越多。后来她甚至把这个做成一个课程，为什么要做这样的案例？因为这种案例是真实的，是贴近老百姓的，而且基本上就能做。把一个什么东西觉得对别人有用，直接放在网站上就卖出去了。这是一套非常有效的方法和习惯。我告诉大家每个步骤该怎么做，其实里面是有方法论的。而且很多人之所以没有做成，是因为一个是不知道该怎么做，另外一个就是受限了。所以我跟大家分享一下，拿这么一张白纸，折成两半以后，在其中的一半就想，你想到什么写什么，遇到的不爽的事情、不开心的事情，什么事一直做一直没有成果，想要什么东西，但是没有的。我给大家举个例子，比如我就随便举个例子，拿今天来说，昨晚没睡好，一条，第二条，早晨没精神，浑身冒汗，一直想减肥，减不下去，最近没有灵感，陷入一个瓶颈里面出不来，做事的时候经常被打断。姑娘，做事不太专注，想到什么就写什么，就写出十条来。很多人说我写不出十条来，那就写二十条，写不出
                                                                                                            20 条怎么办？写出
                                                                                                            100
                                                                                                            条。什么意思？很多人做这个事情老想的是一次就把它做好，就写这个东西，这个不好，这个不好，这个好，不要批判，想到什么就写什么，这个就好。就好像很多人打枪瞄瞄半天，一枪就没打中，还是拿着枪一顿乱枪，总有一枪有可能就干到你。所以各位记住，想有一个好主意的方法是先拥有
                                                                                                            100
                                                                                                            个糟糕的主意，去把这个主意列出来，先列出来，先不管它，先不批判，如果不行，过了明天再列，后天再列就没事，有空的时候花个三分钟、五分钟就干这个事，能理解我的意思吧？列完了以后看看哪个不合适，把它划掉，哪个是合适的，哪个是合适的，有可能把它留下来。很多时候就是生活中的一个小问题、小挫折，比如像
                                                                                                            Uber，就是因为打不着车，这个人打不着车怎么办？就做了个
                                                                                                            Uber。还有大家知道学聘网，在学校的时候找工作找不着，后来怎么办？搞一个学聘网吧，就像我个人来说，很多老伙计说不知道新闻怎么读，从哪获取信息，怎么拆解，怎么读不知道，所以做了一个姜胡日报，包括遇到很多老伙计的问题，把那些问题整理出来，就写了本书叫价值新法，遇到什么样的问题就想到了，就把它写出来。写完了以后注意，这边左侧就是你的想法，就是遇到的挫折、困难、不爽的地方，就别人遇到的问题，把它写出来，划掉一些觉得没意思的，在这边右边这个部分注意，不是想好解决方案才去做。很多人都有一个缺陷，要想好一个完整的解决方案才去做，想着想着就进入陷阱了。最好的方法不是想到一个很好的解决方案，而是想到第一步该怎么做，先把第一步做了再说。举个例子，比如说
                                                                                                            Airbnb，看到这个酒店没有人，就很多人没酒店住了怎么办？那我要的第一步是怎么做？不去想做什么，我做个宏伟的网站招聘，我租个办公室，不是就是把自己家那个床拍一张照片，配个文字，告诉你我们家床外出租，我还还有个早饭，放在网站上了，就这么一个简单动作对吧？那你做完了以后，结果没想到
                                                                                                            Airbnb
                                                                                                            它就火了。我自己特别喜欢的一个案例是什么？就布兰森，大家都知道吗？这哥们去去坐飞机，结果那个飞机晚点了，他就很不爽，他就想我能不能我自己搞个航空公司，但他本身就是一个出版社的，去哪整飞机？没飞机，我能不能租一个飞机？你看他没有想那么多，没有想那么复杂，说好怎么去租飞机？给给波音公司打电话，很多人说，那你啥也不是，你给波音打电话，人拒绝了，对啊就很非常有可能拒绝，但他就打了那个电话，人家就借他了，航空公司就出来了。所以很多时候，你想到了个什么东西，你有一个动作，第一个动作做了，这个事就会有反馈，有了反馈就会有第二个动作，就会有第三个动作。我知道很多人会说什么问题，万一失败了怎么办？就我没有失败的成本，我每次讲这个事情的时候，可能就是个失败的成本，对吧？好，那我告诉你个方法，这是真实发生的事，我自己也经常这么做。我不知道，你平时是不是会和朋友聚餐，或者和朋友有时候出去吃吃饭吃饭，有个朋友来，来了以后你要去招待他，我不知道你一顿饭吃多少，可能是
                                                                                                            500，可能是
                                                                                                            1000，你像我今天正好吃顿饭，1000
                                                                                                            多那好，你把它设一个标准，叫做请客吃饭的标准。平时你可能请朋友喝酒吃饭，多少钱写多少，写上平时多少钱，写多少
                                                                                                            500，还是
                                                                                                            1000，比如我
                                                                                                            1000，我告诉你，设了这个标准以后就很好了。左边这个就是你平时想到的，每天想，没空时，有空的时候想想，蹲卫生间的时候想想，发呆的时候想想，坐到公交车上的时候想一想，然后划掉。右边就是第一步，第一步一出来，只要这个第一步，你一看，它是不是低于你请客吃饭的钱，是不是低于你请客吃饭钱，是低于你请客吃饭钱。相当于我不请客了，我做这个事了，可不可以我去做一个尝试，很多事情的成本是非常低的，没你们想的那么可怕，很多时候就是你想的越多，越可怕，最后你会发现你不做了。比如说像我们那个老伙计，把一个无版权的音乐，打个包放到网站上，挂在那他自己都没想到，也不也不做推流，然后来的人越来越多，越来越多，是不是？很多事情就是只要成本低，你就可以去尝试就好了。这是我说的第二个部分，打破大家的一个认知陷阱。第三件事情我给大家讲，你们要学会给自己挂勋章。很多人有个什么样的勋章，我要把一个事情做成，我做成一个项目，又做成一个什么项目，我告诉你，一个更好的勋章叫失败多少次，我叫他失败
                                                                                                            100，将军就是我要失败
                                                                                                            100
                                                                                                            次。什么意思呢？就是我做个实验，我突然想到，我这个东西能不能挂到网站上，我试试，没成功不要紧，成本很低，最多就是请人吃顿饭的事，这顿饭我不请了，失败一次，接下来我失败了一次，失败两次，失败三次，失败四次，失败五次，失败
                                                                                                            100
                                                                                                            次，这是个荣誉，就失败了
                                                                                                            100
                                                                                                            次，这是个荣誉，你们打过游戏没，失败
                                                                                                            100
                                                                                                            次是个荣誉，你要去集齐这
                                                                                                            100 个荣誉。这
                                                                                                            100
                                                                                                            个荣誉，其实意味着你的成长，意味着你的经验，意味着你开始不断的，接近问题的问题的本身。我不知道大家有没有玩过投壶游戏，玩过投壶游戏，什么投壶游戏？给你个举个例子，有个壶，这边有个箭，瞄准好给你一把金箭，特别好的箭，然后去瞄给你，给你无限长的时间，24
                                                                                                            小时够不够？48
                                                                                                            小时够不够？开始投，你说他中的可能性大还是不中的可能性大？我跟你讲，如果人一个人只能投一次，他可以瞄准
                                                                                                            24
                                                                                                            个小时，他就站在那个位置，我跟你讲，来
                                                                                                            100 个人，我赌
                                                                                                            100
                                                                                                            次，他投不进去。","爆款原因分析":"1.
                                                                                                            内容贴近大众需求：聚焦低成本创业，解决普通人想创业却怕投入高、不知从何入手的痛点，容易引发共鸣。2.
                                                                                                            案例真实可复制：列举老伙计卖白噪音、Airbnb、布兰森开航空公司等案例，真实具体且操作门槛低，让观众觉得
                                                                                                            “自己也能做”，增强可行性。3.
                                                                                                            方法论清晰易懂：提出记录日常痛点、列出想法与第一步行动、以请客吃饭钱为试错成本等具体方法，步骤明确，观众能快速理解并应用。4.
                                                                                                            语言风格接地气：采用口语化表达，如
                                                                                                            “老伙计”“一顿饭换第一桶金”
                                                                                                            等，拉近与观众距离，亲和力强，易被接受。5.
                                                                                                            激发行动欲：强调
                                                                                                            “先行动再完善”“把失败当荣誉”，打破
                                                                                                            “想太多做太少”
                                                                                                            的思维陷阱，鼓励观众立即尝试，符合大众渴望改变却缺乏行动力的心理，能有效调动积极性。6.
                                                                                                            话题热门：围绕
                                                                                                            “创业”“赚钱”
                                                                                                            等大众关注度高的话题，自带流量属性，容易吸引目标受众。"}
                                                                                                        </div><br
                                                                                                            class="container-utlnW2 wrapper-d0Cc1k undefined">
                                                                                                    </div>
                                                                                                </div>
                                                                                            </div>
                                                                                            <div class="suggest-message-list-wrapper-Hn7Sfr"
                                                                                                data-testid="suggest_message_list">
                                                                                                <div class="suggest-list-item suggest-message-LJeEWd"
                                                                                                    data-testid="suggest_message_item">
                                                                                                    <span
                                                                                                        class="title-nLMW1O suggest-list-item-title"
                                                                                                        dir="ltr">白噪音是什么？有哪些类型？</span><span
                                                                                                        role="img"
                                                                                                        class="semi-icon semi-icon-default icon-gW60yM"><svg
                                                                                                            xmlns="http://www.w3.org/2000/svg"
                                                                                                            width="1em"
                                                                                                            height="1em"
                                                                                                            fill="none"
                                                                                                            viewBox="0 0 24 24">
                                                                                                            <path
                                                                                                                fill="currentColor"
                                                                                                                fill-rule="evenodd"
                                                                                                                d="M12.793 3.793a1 1 0 0 1 1.414 0l7.5 7.5a1 1 0 0 1 0 1.414l-7.5 7.5a1 1 0 0 1-1.414-1.414L18.586 13H3a1 1 0 1 1 0-2h15.586l-5.793-5.793a1 1 0 0 1 0-1.414"
                                                                                                                clip-rule="evenodd">
                                                                                                            </path>
                                                                                                        </svg></span>
                                                                                                </div>
                                                                                                <div class="suggest-list-item suggest-message-LJeEWd"
                                                                                                    data-testid="suggest_message_item">
                                                                                                    <span
                                                                                                        class="title-nLMW1O suggest-list-item-title"
                                                                                                        dir="ltr">如何判断白噪音是否有版权？</span><span
                                                                                                        role="img"
                                                                                                        class="semi-icon semi-icon-default icon-gW60yM"><svg
                                                                                                            xmlns="http://www.w3.org/2000/svg"
                                                                                                            width="1em"
                                                                                                            height="1em"
                                                                                                            fill="none"
                                                                                                            viewBox="0 0 24 24">
                                                                                                            <path
                                                                                                                fill="currentColor"
                                                                                                                fill-rule="evenodd"
                                                                                                                d="M12.793 3.793a1 1 0 0 1 1.414 0l7.5 7.5a1 1 0 0 1 0 1.414l-7.5 7.5a1 1 0 0 1-1.414-1.414L18.586 13H3a1 1 0 1 1 0-2h15.586l-5.793-5.793a1 1 0 0 1 0-1.414"
                                                                                                                clip-rule="evenodd">
                                                                                                            </path>
                                                                                                        </svg></span>
                                                                                                </div>
                                                                                                <div class="suggest-list-item suggest-message-LJeEWd"
                                                                                                    data-testid="suggest_message_item">
                                                                                                    <span
                                                                                                        class="title-nLMW1O suggest-list-item-title"
                                                                                                        dir="ltr">推荐一些热门的白噪音视频文案。</span><span
                                                                                                        role="img"
                                                                                                        class="semi-icon semi-icon-default icon-gW60yM"><svg
                                                                                                            xmlns="http://www.w3.org/2000/svg"
                                                                                                            width="1em"
                                                                                                            height="1em"
                                                                                                            fill="none"
                                                                                                            viewBox="0 0 24 24">
                                                                                                            <path
                                                                                                                fill="currentColor"
                                                                                                                fill-rule="evenodd"
                                                                                                                d="M12.793 3.793a1 1 0 0 1 1.414 0l7.5 7.5a1 1 0 0 1 0 1.414l-7.5 7.5a1 1 0 0 1-1.414-1.414L18.586 13H3a1 1 0 1 1 0-2h15.586l-5.793-5.793a1 1 0 0 1 0-1.414"
                                                                                                                clip-rule="evenodd">
                                                                                                            </path>
                                                                                                        </svg></span>
                                                                                                </div>
                                                                                            </div>
                                                                                            <div
                                                                                                class="container-vixupL">
                                                                                                <div class="banner-LADhRu"
                                                                                                    data-testid="after_message_download_desktop_button">
                                                                                                    <div
                                                                                                        class="flex items-center">
                                                                                                        <div
                                                                                                            class="avatar-wrap-Sweopk">
                                                                                                            <img src="data:image/png;base64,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"
                                                                                                                style="width: 18px; height: 18px;">
                                                                                                        </div>
                                                                                                    </div>
                                                                                                    <div
                                                                                                        class="s-font-small text-s-color-text-secondary mr-4 ml-6">
                                                                                                        下载豆包电脑版，体验更强大的
                                                                                                        AI 能力</div><span
                                                                                                        role="img"
                                                                                                        class="semi-icon semi-icon-default text-12 p-2"><svg
                                                                                                            xmlns="http://www.w3.org/2000/svg"
                                                                                                            width="1em"
                                                                                                            height="1em"
                                                                                                            fill="none"
                                                                                                            viewBox="0 0 24 24">
                                                                                                            <path
                                                                                                                fill="currentColor"
                                                                                                                fill-rule="evenodd"
                                                                                                                d="M12.793 3.793a1 1 0 0 1 1.414 0l7.5 7.5a1 1 0 0 1 0 1.414l-7.5 7.5a1 1 0 0 1-1.414-1.414L18.586 13H3a1 1 0 1 1 0-2h15.586l-5.793-5.793a1 1 0 0 1 0-1.414"
                                                                                                                clip-rule="evenodd">
                                                                                                            </path>
                                                                                                        </svg></span>
                                                                                                </div>
                                                                                            </div>
                                                                                        </div>
                                                                                    </div>
                                                                                </div>
                                                                            </div>
                                                                        </div>
                                                                    </div>
                                                                </div>
                                                            </div>
                                                            <div class="top-lAPxtl">
                                                                <div class="container-arOxqB chrome70-container"
                                                                    style="--right-side-width: 0px; --left-side-width: 0px; --center-content-max-width: 848px;">
                                                                    <div class="inner-FyM8gE top-item-HCGPwK"></div>
                                                                </div>
                                                            </div>
                                                        </div>
                                                    </div>
                                                </div>
                                                <div class="container-arOxqB chrome70-container"
                                                    style="--right-side-width: 0px; --left-side-width: 0px; --center-content-max-width: 848px;">
                                                    <div class="inner-FyM8gE">
                                                        <div>
                                                            <div class="container-HRpMdH to-bottom-button-Bs3jaG"><span
                                                                    role="img"
                                                                    class="semi-icon semi-icon-default icon-W5bbS1"><svg
                                                                        xmlns="http://www.w3.org/2000/svg" width="1em"
                                                                        height="1em" fill="none" viewBox="0 0 24 24">
                                                                        <path fill="currentColor"
                                                                            d="M21.707 7.293a1 1 0 0 0-1.414 0L12 15.586 3.707 7.293a1 1 0 0 0-1.414 1.414L10.586 17a2 2 0 0 0 2.828 0l8.293-8.293a1 1 0 0 0 0-1.414">
                                                                        </path>
                                                                    </svg></span></div>
                                                        </div>
                                                    </div>
                                                </div>
                                                <div>
                                                </div>
                                            </div>
                                        </div>
                                        <div class="footer-Wl2Pj7">
                                            <div class="container-arOxqB chrome70-container"
                                                style="--right-side-width: 0px; --left-side-width: 0px; --center-content-max-width: 848px;">
                                                <div class="inner-FyM8gE">
                                                    <div class="footer-Vgmfgx">
                                                        <div class="chat-footer-action-wrapper-jnLqQY invisible-3vuyk7"
                                                            data-testid="chat_footer_skill_bar">
                                                            <div class="flex-1 min-w-0 pt-10 pl-8 outline-none flex"
                                                                aria-expanded="false" aria-haspopup="dialog"
                                                                tabindex="0" aria-controls="b2lypg6"
                                                                data-popupid="b2lypg6">
                                                                <div class="bp5-overflow-list">
                                                                    <div
                                                                        class="skill-bar-item-wrap pr-6 skill-bar-button">
                                                                        <div class="skill-bar-item-lEBfE8 hover-highlight-b63SC1 hoverable-BHlIr5 activable-jsOe0W"
                                                                            data-testid="skill_bar_button_2">
                                                                            <div class="icon-CWGO4F"><span role="img"
                                                                                    class="semi-icon semi-icon-default"><svg
                                                                                        xmlns="http://www.w3.org/2000/svg"
                                                                                        width="1em" height="1em"
                                                                                        fill="none" viewBox="0 0 24 24">
                                                                                        <path fill="currentColor"
                                                                                            fill-rule="evenodd"
                                                                                            d="M5.122 8.242a.356.356 0 0 0 .355-.315c.167-.994.313-1.504.63-1.82.314-.316.822-.463 1.81-.63a.36.36 0 0 0 .325-.355.356.356 0 0 0-.325-.356c-.988-.167-1.496-.314-1.81-.63-.317-.316-.463-.826-.63-1.819A.356.356 0 0 0 5.122 2a.36.36 0 0 0-.357.316c-.167.993-.313 1.503-.629 1.82-.315.316-.822.463-1.808.63A.356.356 0 0 0 2 5.122c0 .193.147.332.326.356.988.166 1.496.31 1.81.624.316.314.462.825.63 1.826.029.178.17.314.356.314m14.42-2.05-2.383-2.383-1.229 1.23 2.382 2.382zm-2.49 2.49L14.668 6.3l-9.476 9.475 2.383 2.382zm1.368-6.134 2.383 2.382a1.784 1.784 0 0 1 0 2.523L8.655 19.6a1.8 1.8 0 0 1-.99.502l-4.017.618a.892.892 0 0 1-1.017-1.017l.618-4.017c.057-.375.233-.722.501-.99L15.898 2.548a1.783 1.783 0 0 1 2.522 0m.98 19.111a.46.46 0 0 1-.456.405.466.466 0 0 1-.459-.403c-.215-1.289-.403-1.945-.808-2.35-.405-.403-1.057-.587-2.328-.802a.464.464 0 0 1-.419-.456c0-.245.184-.434.422-.458 1.268-.215 1.92-.404 2.325-.81s.593-1.063.808-2.34a.466.466 0 0 1 .46-.407c.243 0 .421.176.456.408.214 1.276.402 1.932.808 2.339.406.406 1.058.595 2.328.81a.46.46 0 0 1 .419.458c0 .243-.185.43-.418.457-1.27.214-1.923.402-2.329.808-.405.407-.594 1.063-.808 2.341"
                                                                                            clip-rule="evenodd"></path>
                                                                                    </svg></span></div>
                                                                            <div class="text-JSJKLD">帮我写作</div>
                                                                        </div>
                                                                    </div>
                                                                    <div class="bp5-overflow-list-spacer"></div>
                                                                </div>
                                                            </div>
                                                        </div>
                                                        <div class="w-full h-0"></div>
                                                        <div class="w-full" data-testid="chat_input"
                                                            data-onboarding-id="chat_input">
                                                            <div class="w-full h-0" aria-label="skill-at-anchor"
                                                                aria-expanded="false" aria-haspopup="dialog"
                                                                tabindex="0" aria-controls="eyhm7tz"
                                                                data-popupid="eyhm7tz"></div>
                                                            <div class="input-content-container-zs4WWA"
                                                                data-testid="chat_input">
                                                                <div
                                                                    class="popover-dqWeKB input-popover-_eegNS transition-exited-xCTNYR">
                                                                </div>
                                                                <div class="container-QrxCka guidance-input-yVXP1I">
                                                                    <div class="custom-area-wrapper-e6UKsv">
                                                                        <div class="placeholder-Kgrpqi"></div>
                                                                    </div>
                                                                    <div class="editor-container-yj5w_H"
                                                                        style="--custom-area-height: 0px;">
                                                                        <div class="editor-wrapper-AdiwSu">
                                                                            <div
                                                                                class="container-Yy6Qj7 editor-u_GcDR textarea-_we01u custom-scrollbar-rtOU70 semi-input-textarea-wrapper">
                                                                                <textarea dir="ltr" rows="1"
                                                                                    autocomplete="off"
                                                                                    data-testid="chat_input_input"
                                                                                    cols="20"
                                                                                    class="semi-input-textarea semi-input-textarea-autosize"
                                                                                    placeholder="发消息、输入 @ 或 / 选择技能"
                                                                                    style="height: 24px;"></textarea>
                                                                            </div>
                                                                        </div>
                                                                        <div class="bottom-wrapper-PqK2vl">
                                                                            <div class="left-tools-wrapper-INTHKl">
                                                                                <div class="bp5-overflow-list overflow-list-NyrGXN"
                                                                                    style="--chat-input-tool-button-overflow-list-gap: 8px;">
                                                                                    <button tabindex="0"
                                                                                        data-testid="upload_file_button"
                                                                                        class="semi-button semi-button-primary samantha-button-Gqjh9l tertiary-a_ZJsN medium-MN8t8q icon-kJ70hQ icon-only-bBTFy7 button-VMDZon semi-button-with-icon semi-button-with-icon-only"
                                                                                        type="button"
                                                                                        aria-disabled="false"
                                                                                        aria-describedby="jvivjpk"
                                                                                        data-popupid="jvivjpk"><span
                                                                                            class="semi-button-content"><span
                                                                                                role="img"
                                                                                                class="semi-icon semi-icon-default block !text-16"><svg
                                                                                                    xmlns="http://www.w3.org/2000/svg"
                                                                                                    width="1em"
                                                                                                    height="1em"
                                                                                                    fill="none"
                                                                                                    viewBox="0 0 24 24">
                                                                                                    <path
                                                                                                        fill="currentColor"
                                                                                                        fill-rule="evenodd"
                                                                                                        d="M9.035 15.956a1.29 1.29 0 0 0 1.821-.004l6.911-6.911a3.15 3.15 0 0 0 0-4.457l-.034-.034a3.15 3.15 0 0 0-4.456 0l-7.235 7.234a5.031 5.031 0 0 0 7.115 7.115l6.577-6.577a1.035 1.035 0 0 1 1.463 1.464l-6.576 6.577A7.1 7.1 0 0 1 4.579 10.32l7.235-7.234a5.22 5.22 0 0 1 7.382 0l.034.034a5.22 5.22 0 0 1 0 7.383l-6.91 6.91a3.36 3.36 0 0 1-4.741.012l-.006-.005-.012-.011a3.346 3.346 0 0 1 0-4.732L12.76 7.48a1.035 1.035 0 0 1 1.464 1.463l-5.198 5.198a1.277 1.277 0 0 0 0 1.805z"
                                                                                                        clip-rule="evenodd">
                                                                                                    </path>
                                                                                                </svg></span></span></button><input
                                                                                        data-testid="upload-file-input"
                                                                                        class="hidden" multiple=""
                                                                                        type="file"
                                                                                        accept=".pdf, .txt, .csv, .docx, .doc, .xlsx, .xls, .pptx, .ppt, .md, .mobi, .epub, .png, .jpeg, .jpg, .webp,"><button
                                                                                        data-checked="true"
                                                                                        data-testid="deep_think_select_button"
                                                                                        aria-expanded="false"
                                                                                        aria-haspopup="dialog"
                                                                                        tabindex="0"
                                                                                        class="semi-button semi-button-primary samantha-button-Gqjh9l tertiary-a_ZJsN medium-MN8t8q icon-kJ70hQ button-VMDZon active-yFXB5l semi-button-with-icon"
                                                                                        type="button"
                                                                                        aria-disabled="false"
                                                                                        aria-controls="tajz0o7"
                                                                                        data-popupid="tajz0o7"><span
                                                                                            class="semi-button-content"><span
                                                                                                role="img"
                                                                                                class="semi-icon semi-icon-default"><svg
                                                                                                    xmlns="http://www.w3.org/2000/svg"
                                                                                                    width="1em"
                                                                                                    height="1em"
                                                                                                    fill="none"
                                                                                                    viewBox="0 0 24 24">
                                                                                                    <path
                                                                                                        fill="currentColor"
                                                                                                        fill-rule="evenodd"
                                                                                                        d="M2.059 6.209c-.14-.932-.098-2.259.897-3.253.994-.995 2.321-1.037 3.253-.897.98.147 2.02.556 3.026 1.084.878.46 1.81 1.052 2.765 1.753a22 22 0 0 1 2.765-1.753c1.007-.527 2.046-.937 3.026-1.084.932-.14 2.259-.097 3.253.897s1.037 2.321.897 3.253c-.147.98-.557 2.02-1.084 3.026-.46.878-1.052 1.81-1.753 2.765l.055.075a6.2 6.2 0 0 0-2.86.22l.246-.295a33 33 0 0 0-2.165-2.38A33 33 0 0 0 12 7.455 33 33 0 0 0 9.62 9.62 33 33 0 0 0 7.455 12a33 33 0 0 0 2.165 2.38A33 33 0 0 0 12 16.545q.147-.121.294-.245a6.2 6.2 0 0 0-.219 2.859L12 19.104a22 22 0 0 1-2.766 1.754c-1.006.527-2.045.936-3.025 1.083-.932.14-2.259.098-3.253-.897-.995-.994-1.037-2.321-.897-3.253.147-.98.556-2.02 1.084-3.026A22 22 0 0 1 4.896 12a22 22 0 0 1-1.753-2.766C2.616 8.228 2.206 7.19 2.059 6.21m2.325-1.825c.892-.892 3.238-.1 5.969 1.816-.724.613-1.45 1.28-2.161 1.992a36 36 0 0 0-1.992 2.16c-1.916-2.73-2.708-5.076-1.816-5.968m0 15.232c-.892-.892-.1-3.238 1.816-5.969.613.724 1.28 1.449 1.992 2.16.712.713 1.437 1.38 2.161 1.993-2.73 1.916-5.077 2.708-5.97 1.816M15.808 8.192a36 36 0 0 1 1.992 2.16c1.915-2.73 2.708-5.076 1.816-5.968s-3.238-.1-5.969 1.816c.724.613 1.45 1.28 2.161 1.992"
                                                                                                        clip-rule="evenodd">
                                                                                                    </path>
                                                                                                    <path
                                                                                                        fill="currentColor"
                                                                                                        d="M12 14.019a2.02 2.02 0 1 0 0-4.04 2.02 2.02 0 0 0 0 4.04M19.512 18.989l-.99-2.63h-.035l-.999 2.63z">
                                                                                                    </path>
                                                                                                    <path
                                                                                                        fill="currentColor"
                                                                                                        fill-rule="evenodd"
                                                                                                        d="M24 18.5a5.5 5.5 0 1 1-11 0 5.5 5.5 0 0 1 11 0m-6.307-2.655a.87.87 0 0 1 1.614 0l1.912 4.755a.51.51 0 1 1-.949.372l-.449-1.177h-2.642l-.45 1.177a.51.51 0 1 1-.948-.372z"
                                                                                                        clip-rule="evenodd">
                                                                                                    </path>
                                                                                                </svg></span><span
                                                                                                class="semi-button-content-right"
                                                                                                x-semi-prop="children">
                                                                                                <div
                                                                                                    class="flex items-center">
                                                                                                    深度思考: 自动</div>
                                                                                            </span></span></button>
                                                                                    <div class="relative"><button
                                                                                            chatid="15911435049397762"
                                                                                            chattype="0"
                                                                                            data-testid="chat-input-all-skill-button"
                                                                                            aria-expanded="false"
                                                                                            aria-haspopup="dialog"
                                                                                            tabindex="0"
                                                                                            class="semi-button semi-button-primary samantha-button-Gqjh9l tertiary-a_ZJsN medium-MN8t8q icon-kJ70hQ tool-button-H7mj_a button-VMDZon semi-button-with-icon"
                                                                                            type="button"
                                                                                            aria-disabled="false"
                                                                                            aria-controls="78skz6i"
                                                                                            data-popupid="78skz6i"><span
                                                                                                class="semi-button-content"><span
                                                                                                    role="img"
                                                                                                    class="semi-icon semi-icon-default !text-16"><svg
                                                                                                        xmlns="http://www.w3.org/2000/svg"
                                                                                                        width="1em"
                                                                                                        height="1em"
                                                                                                        fill="none"
                                                                                                        viewBox="0 0 24 24">
                                                                                                        <path
                                                                                                            fill="currentColor"
                                                                                                            fill-rule="evenodd"
                                                                                                            d="M17.377 11.625a.57.57 0 0 0 .569-.504c.267-1.592.502-2.41 1.007-2.917s1.319-.74 2.902-1.007a.576.576 0 0 0 .52-.57.57.57 0 0 0-.522-.57c-1.582-.269-2.395-.504-2.9-1.01-.505-.507-.74-1.324-1.007-2.914-.043-.289-.265-.508-.57-.508-.299 0-.524.219-.571.506-.268 1.592-.502 2.409-1.008 2.916-.504.506-1.316.741-2.897 1.01a.57.57 0 0 0-.525.57c0 .31.236.532.521.57 1.585.266 2.397.495 2.902 1 .505.503.74 1.32 1.007 2.926a.58.58 0 0 0 .572.502M4.25 2.125c-1.1 0-2 .9-2 2V9c0 1.1.9 2 2 2H9c1.1 0 2-.9 2-2V4.125c0-1.1-.9-2-2-2zm0 2H9V9H4.25zM13 15c0-1.1.9-2 2-2h4.75c1.1 0 2 .9 2 2v4.75c0 .85-.9 1.75-2 2H15c-1.1-.25-2-.9-2-2zm6.75 0H15v4.75h4.75zm-15.5-2c-1.1 0-2 .9-2 2v4.75c0 1.1.9 2 2 2H9c1.1 0 2-.9 2-2V15c0-1.1-.9-2-2-2zm0 2H9v4.75H4.25z"
                                                                                                            clip-rule="evenodd">
                                                                                                        </path>
                                                                                                    </svg></span><span
                                                                                                    class="semi-button-content-right"
                                                                                                    x-semi-prop="children">
                                                                                                    <div
                                                                                                        class="flex items-center">
                                                                                                        技能</div>
                                                                                                </span></span></button>
                                                                                    </div>
                                                                                    <div
                                                                                        class="bp5-overflow-list-spacer">
                                                                                    </div>
                                                                                </div>
                                                                            </div>
                                                                            <div class="tools-placeholder-QV9wFb"></div>
                                                                            <div class="right-tools-wrapper-HlP9ga">
                                                                                <div class="container-T4Zbge">
                                                                                    <div class="left-area-H3i4EB">
                                                                                        <div class="flex items-center">
                                                                                            <div
                                                                                                class="container-TBcedY">
                                                                                                <div aria-expanded="false"
                                                                                                    aria-haspopup="dialog"
                                                                                                    class=""
                                                                                                    tabindex="0"
                                                                                                    aria-controls="jasf7nd"
                                                                                                    data-popupid="jasf7nd">
                                                                                                    <div class="wrapper-sdben9 tool-button-H7mj_a"
                                                                                                        data-testid="screenshot-button"
                                                                                                        tabindex="0"
                                                                                                        aria-describedby="1aj7u5l"
                                                                                                        data-popupid="1aj7u5l">
                                                                                                        <span role="img"
                                                                                                            class="semi-icon semi-icon-default screenshotIcon-M7WJ10"><svg
                                                                                                                xmlns="http://www.w3.org/2000/svg"
                                                                                                                width="1em"
                                                                                                                height="1em"
                                                                                                                fill="none"
                                                                                                                viewBox="0 0 24 24">
                                                                                                                <path
                                                                                                                    fill="currentColor"
                                                                                                                    fill-rule="evenodd"
                                                                                                                    d="M18.042 1.706a1 1 0 0 0-1.392.245l-4.74 6.77-4.74-6.77A1 1 0 0 0 5.53 3.098l5.158 7.366-2.715 3.878a4.002 4.002 0 0 0-3.697 7.023 4 4 0 0 0 5.335-5.876l2.297-3.281 2.298 3.28a4.002 4.002 0 0 0 5.335 5.877 4 4 0 0 0-3.697-7.023l-2.715-3.878 5.158-7.366a1 1 0 0 0-.246-1.392M8.21 19.236a2 2 0 1 0-3.277-2.294 2 2 0 0 0 3.277 2.294m7.4 0a2 2 0 1 1 3.277-2.295 2 2 0 0 1-3.276 2.295"
                                                                                                                    clip-rule="evenodd">
                                                                                                                </path>
                                                                                                            </svg></span>
                                                                                                    </div>
                                                                                                </div>
                                                                                            </div>
                                                                                            <div
                                                                                                class="container-YxRp9m tool-button-H7mj_a">
                                                                                                <div data-testid="asr_btn"
                                                                                                    class="mic-container-cr1fU5 cursor-pointer"
                                                                                                    tabindex="0"
                                                                                                    aria-describedby="r23ff53"
                                                                                                    data-popupid="r23ff53">
                                                                                                    <span role="img"
                                                                                                        class="semi-icon semi-icon-default icon-mic-S8J9fm"><svg
                                                                                                            xmlns="http://www.w3.org/2000/svg"
                                                                                                            width="1em"
                                                                                                            height="1em"
                                                                                                            fill="none"
                                                                                                            viewBox="0 0 24 24">
                                                                                                            <path
                                                                                                                fill="currentColor"
                                                                                                                fill-rule="evenodd"
                                                                                                                d="M12 2.5A2.5 2.5 0 0 1 14.5 5v6a2.5 2.5 0 0 1-5 0V5A2.5 2.5 0 0 1 12 2.5M7.5 5a4.5 4.5 0 0 1 9 0v6a4.5 4.5 0 1 1-9 0zm-2 4a1 1 0 0 0-2 0v2c0 4.213 3.26 7.928 7.5 8.44V21H7.3a1 1 0 1 0 0 2h9.4a1 1 0 1 0 0-2H13v-1.56c4.24-.512 7.5-4.227 7.5-8.44V9a1 1 0 1 0-2 0v2c0 3.46-2.915 6.5-6.5 6.5S5.5 14.46 5.5 11z"
                                                                                                                clip-rule="evenodd">
                                                                                                            </path>
                                                                                                        </svg></span>
                                                                                                </div>
                                                                                            </div>
                                                                                        </div>
                                                                                    </div>
                                                                                    <div
                                                                                        class="splitLineWrapper-AjtWJo">
                                                                                        <div class="splitLine-HjMFiZ">
                                                                                        </div>
                                                                                    </div>
                                                                                    <div class="right-area-zo66jb">
                                                                                        <div class="container-HayrIA break-btn-Rv8NnA !hidden"
                                                                                            data-testid="chat_input_local_break_button"
                                                                                            tabindex="0"
                                                                                            aria-describedby="rv8m1f1"
                                                                                            data-popupid="rv8m1f1"><span
                                                                                                role="img"
                                                                                                class="semi-icon semi-icon-default icon-ue0CiT"><svg
                                                                                                    xmlns="http://www.w3.org/2000/svg"
                                                                                                    width="1em"
                                                                                                    height="1em"
                                                                                                    fill="none"
                                                                                                    viewBox="0 0 24 24">
                                                                                                    <path
                                                                                                        fill="currentColor"
                                                                                                        fill-rule="evenodd"
                                                                                                        d="M12 23c6.075 0 11-4.925 11-11S18.075 1 12 1 1 5.925 1 12s4.925 11 11 11m0-20a9 9 0 1 1 0 18 9 9 0 0 1 0-18m-2 5.5A1.5 1.5 0 0 0 8.5 10v4a1.5 1.5 0 0 0 1.5 1.5h4a1.5 1.5 0 0 0 1.5-1.5v-4A1.5 1.5 0 0 0 14 8.5z"
                                                                                                        clip-rule="evenodd">
                                                                                                    </path>
                                                                                                </svg></span></div>
                                                                                        <div
                                                                                            class="container-LQV0KD send-btn-wrapper">
                                                                                            <span class=""
                                                                                                style="display: inline-block; cursor: not-allowed;"
                                                                                                tabindex="0"
                                                                                                aria-describedby="15kpxzr"
                                                                                                data-popupid="15kpxzr"><button
                                                                                                    disabled=""
                                                                                                    id="flow-end-msg-send"
                                                                                                    aria-disabled="true"
                                                                                                    aria-label="发送"
                                                                                                    data-testid="chat_input_send_button"
                                                                                                    class="semi-button semi-button-disabled semi-button-primary-disabled send-btn-gNkciw semi-button-with-icon semi-button-with-icon-only"
                                                                                                    type="button"
                                                                                                    style="pointer-events: none;"><span
                                                                                                        class="semi-button-content"><span
                                                                                                            role="img"
                                                                                                            class="semi-icon semi-icon-default send-btn-icon-g2PbME"><svg
                                                                                                                xmlns="http://www.w3.org/2000/svg"
                                                                                                                width="1em"
                                                                                                                height="1em"
                                                                                                                fill="none"
                                                                                                                viewBox="0 0 24 24">
                                                                                                                <path
                                                                                                                    fill="currentColor"
                                                                                                                    d="m3.543 8.883 7.042-7.047a2 2 0 0 1 2.828 0l7.043 7.046a1 1 0 0 1 0 1.415l-.701.701a1 1 0 0 1-1.414 0L13.3 5.956v15.792a1 1 0 0 1-1 1h-.99a1 1 0 0 1-1-1V6.342l-4.654 4.656a1 1 0 0 1-1.414 0l-.7-.7a1 1 0 0 1 0-1.415">
                                                                                                                </path>
                                                                                                            </svg></span></span></button></span>
                                                                                        </div>
                                                                                    </div>
                                                                                </div>
                                                                            </div>
                                                                        </div>
                                                                    </div>
                                                                </div>
                                                            </div>
                                                            <div>
                                                            </div>
                                                        </div>
                                                        <div class="h-12"></div>
                                                    </div>
                                                </div>
                                            </div>
                                        </div>
                                        <div class="drop-area-UShWp0">
                                            <div class="w-full h-full border-box flex items-center justify-center border-[0.5px] border-dashed border-[#0000004D] rounded-16 bg-[#FFFFFFcc]"
                                                style="backdrop-filter: blur(4px);">
                                                <div class="max-w-360 flex flex-col items-center"
                                                    data-testid="file_drop_area"><img
                                                        src="//lf-flow-web-cdn.doubao.com/obj/flow-doubao/doubao/web/static/image/intro.f431d8b2.png"
                                                        class="w-140 h-120">
                                                    <div
                                                        class="mt-8 s-font-h2 text-[var(--s-color-text-static-black-primary)]">
                                                        在此处拖放文件</div>
                                                    <div
                                                        class="mt-4 s-font-small text-[var(--s-color-text-static-black-tertiary)] text-center">
                                                        文件数量：最多 50 个, 文件类型：pdf, txt, csv, docx, doc, xlsx, xls, pptx,
                                                        ppt, md, mobi, epub</div>
                                                </div>
                                            </div>
                                        </div>
                                    </div>
                                </div>
                            </main>
                        </div>
                        <aside data-testid="samantha_layout_right_side"
                            class="right-side-rWLnok right-side--expand-off-ZCJFny transition-transform duration-500"
                            style="--left-side-width: 280px; --sash-pct: calc(35vw + var(--left-side-width));">
                            <div
                                class="w-full h-full bg-s-color-bg-primary pt-56 px-56 pb-28 overflow-hidden container-uyCLLy">
                                <div class="w-[57%] h-80 rounded-s-radius-s bg-[rgba(0,0,0,0.03)]"></div>
                                <div class="mt-36" style="opacity: 0.8;">
                                    <div class="w-[28%] h-60 rounded-s-radius-s bg-[rgba(0,0,0,0.03)]"></div>
                                    <div class="mt-24 h-40 rounded-s-radius-s bg-[rgba(0,0,0,0.03)]"></div>
                                    <div class="mt-24 w-[84%] h-40 rounded-s-radius-s bg-[rgba(0,0,0,0.03)]"></div>
                                </div>
                                <div class="mt-36" style="opacity: 0.5;">
                                    <div class="w-[28%] h-60 rounded-s-radius-s bg-[rgba(0,0,0,0.03)]"></div>
                                    <div class="mt-24 h-40 rounded-s-radius-s bg-[rgba(0,0,0,0.03)]"></div>
                                    <div class="mt-24 w-[84%] h-40 rounded-s-radius-s bg-[rgba(0,0,0,0.03)]"></div>
                                </div>
                                <div class="mt-36" style="opacity: 0.3;">
                                    <div class="w-[28%] h-60 rounded-s-radius-s bg-[rgba(0,0,0,0.03)]"></div>
                                    <div class="mt-24 h-40 rounded-s-radius-s bg-[rgba(0,0,0,0.03)]"></div>
                                    <div class="mt-24 w-[84%] h-40 rounded-s-radius-s bg-[rgba(0,0,0,0.03)]"></div>
                                </div>
                            </div>
                        </aside>
                    </div>
                </div>
            </div>
            <div class="flow-web-skeleton">
                <div class="flow-web-skeleton__logo" style="display: none;"><img
                        src="https://lf-flow-web-cdn.doubao.com/obj/flow-doubao/doubao/logo-doubao-overflow.png"
                        class="h-60 w-60 top-1/2 absolute"
                        style="transform:translate(-50%,-50%);left:50%;width:60px;height:60px"></div>
                <div class="flow-web-skeleton__chat">
                    <div class="container">
                        <aside class="chat-sidebar">
                            <div class="chat-item-header">
                                <div class="chat-item-avatar skeleton"></div>
                                <div class="chat-item-main">
                                    <div class="chat-item-name skeleton"></div>
                                </div>
                            </div>
                            <div class="chat-item-desc skeleton"></div>
                            <div>
                                <div class="chat-item" style="opacity:.08">
                                    <div class="chat-item-main">
                                        <div class="chat-item-new-name skeleton"></div>
                                    </div>
                                </div>
                                <div class="chat-item" style="opacity:.07">
                                    <div class="chat-item-main">
                                        <div class="chat-item-new-name skeleton"></div>
                                    </div>
                                </div>
                                <div class="chat-item" style="opacity:.06">
                                    <div class="chat-item-main">
                                        <div class="chat-item-new-name skeleton"></div>
                                    </div>
                                </div>
                                <div class="chat-item" style="opacity:.05">
                                    <div class="chat-item-main">
                                        <div class="chat-item-new-name skeleton"></div>
                                    </div>
                                </div>
                                <div class="chat-item" style="opacity:.04">
                                    <div class="chat-item-main">
                                        <div class="chat-item-new-name skeleton"></div>
                                    </div>
                                </div>
                            </div>
                        </aside>
                        <div class="chat-main">
                            <div class="chat-main-content">
                                <div class="chat-main-content-main">
                                    <div class="chat-main-header chat-main-padding"></div>
                                    <div class="chat-main-messages chat-main-padding">
                                        <div class="message-container-wrapper">
                                            <div class="message-container">
                                                <div class="message-area">
                                                    <div class="skeleton"
                                                        style="height:36px;border-radius:10px;margin-bottom:22px;width:66%;margin-top:6px">
                                                    </div>
                                                    <div class="skeleton"
                                                        style="height:36px;border-radius:10px;margin-bottom:22px;width:100%">
                                                    </div>
                                                    <div class="skeleton"
                                                        style="height:36px;border-radius:10px;margin-bottom:22px;width:33%">
                                                    </div>
                                                </div>
                                            </div>
                                        </div>
                                    </div>
                                    <div class="chat-main-guidance chat-main-padding" style="display: none;">
                                        <div class="chat-main-greeting"></div>
                                        <div class="chat-main-input">
                                            <div class="chat-input">
                                                <div class="chat-input-content"></div>
                                                <div class="chat-input-tool"></div>
                                                <div class="chat-input-tool"></div>
                                                <div class="chat-input-button"></div>
                                            </div>
                                        </div>
                                        <div class="chat-main-skill-bar-wrapper">
                                            <div class="chat-main-skill-bar chat-main-skill-bar-skeleton">
                                                <div class="skill-item"></div>
                                                <div class="skill-item"></div>
                                                <div class="skill-item"></div>
                                                <div class="skill-item"></div>
                                                <div class="skill-item"></div>
                                                <div class="skill-item"></div>
                                                <div class="skill-item"></div>
                                                <div class="skill-item"></div>
                                                <div class="skill-item"></div>
                                                <div class="skill-item"></div>
                                                <div class="skill-item"></div>
                                                <div class="skill-item"></div>
                                                <div class="skill-item"></div>
                                                <div class="skill-item"></div>
                                                <div class="skill-item"></div>
                                            </div>
                                            <div class="chat-main-skill-bar">
                                                <div class="skill-item"></div>
                                                <div class="skill-item"></div>
                                                <div class="skill-item"></div>
                                                <div class="skill-item"></div>
                                                <div class="skill-item"></div>
                                                <div class="skill-item"></div>
                                                <div class="skill-item"></div>
                                                <div class="skill-item"></div>
                                                <div class="skill-item"></div>
                                                <div class="skill-item"></div>
                                                <div class="skill-item"></div>
                                                <div class="skill-item"></div>
                                                <div class="skill-item"></div>
                                                <div class="skill-item"></div>
                                                <div class="skill-item"></div>
                                            </div>
                                        </div>
                                    </div>
                                    <div class="chat-main-footer chat-main-padding" style="display: none;">
                                        <div class="chat-main-input" style="margin-bottom:20px">
                                            <div class="chat-input">
                                                <div class="chat-input-content"></div>
                                                <div class="chat-input-tool"></div>
                                                <div class="chat-input-tool"></div>
                                                <div class="chat-input-button"></div>
                                            </div>
                                        </div>
                                    </div>
                                </div>
                            </div>
                        </div>
                        <div class="chat-canvas-container">
                            <div class="chat-canvas-title"></div>
                            <div class="chat-canvas-item" style="opacity:.8">
                                <div class="chat-canvas-item-h"></div>
                                <div class="chat-canvas-item-p-f"></div>
                                <div class="chat-canvas-item-p-l"></div>
                            </div>
                            <div class="chat-canvas-item" style="opacity:.5">
                                <div class="chat-canvas-item-h"></div>
                                <div class="chat-canvas-item-p-f"></div>
                                <div class="chat-canvas-item-p-l"></div>
                            </div>
                            <div class="chat-canvas-item" style="opacity:.3">
                                <div class="chat-canvas-item-h"></div>
                                <div class="chat-canvas-item-p-f"></div>
                                <div class="chat-canvas-item-p-l"></div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
    </div>
</template>

<script>
export default {
    name: 'test',
    data() {
        return {
            msg: '测试'
        }
    },
    methods: {

    }
}
</script>
